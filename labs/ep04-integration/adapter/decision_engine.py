"""Adapter to an external decision engine (EP04), contract rattle-lab.decision/1.

The engine is a separate program. For each request the adapter starts it with
the policy file, writes one JSON request on its standard input, and reads one
JSON response from its standard output. The adapter fails closed: whatever goes
wrong (bad request, engine missing, timeout, crash, output that does not follow
the contract to the letter), the answer is deny, with a reason that says why.
Only a well-formed allow from the expected engine, for this request, is allow.

This module proves nothing about any engine. It checks the shape of what an
engine says, not whether the engine is right; the shared vectors do that.

POSIX only (process groups, selectors on pipes). Standard library only.
SPDX-License-Identifier: Apache-2.0
"""

import json
import os
import re
import secrets
import selectors
import signal
import subprocess
import sys
import time
from dataclasses import dataclass

CONTRACT = "rattle-lab.decision/1"

ACTIONS = ("read", "write", "delete")

# Reasons an engine may give (EP02's vocabulary, unchanged).
ENGINE_DENY_REASONS = ("no-matching-rule", "invalid-action", "invalid-path")
RULE_REASON = re.compile(r"\A(allow|deny)-rule:([1-9][0-9]{0,5})\Z")

# Reasons only the adapter gives. Each one is a deny.
REQUEST_INVALID = "request-invalid"
ENGINE_UNAVAILABLE = "engine-unavailable"
ENGINE_TIMEOUT = "engine-timeout"
ENGINE_CRASHED = "engine-crashed"
ENGINE_INVALID_OUTPUT = "engine-invalid-output"
ADAPTER_REASONS = (
    REQUEST_INVALID,
    ENGINE_UNAVAILABLE,
    ENGINE_TIMEOUT,
    ENGINE_CRASHED,
    ENGINE_INVALID_OUTPUT,
)

MAX_PRINCIPAL = 128
MAX_ACTION = 32
MAX_PATH = 4096
DEFAULT_TIMEOUT = 2.0
DEFAULT_MAX_OUTPUT = 4096
MAX_STDERR_KEPT = 2048

RESPONSE_KEYS = frozenset({"contract", "id", "decision", "reason", "engine"})
ENGINE_KEYS = frozenset({"name", "rattle"})
ENGINE_NAME = re.compile(r"\A[a-z0-9][a-z0-9.-]{0,63}\Z")


@dataclass(frozen=True)
class Engine:
    """What an engine says it is. The adapter refuses any other identity."""

    name: str
    rattle: bool


@dataclass(frozen=True)
class Decision:
    """One answer. `fault` is set when the adapter, not the engine, decided."""

    decision: str
    reason: str
    request_id: str
    engine: Engine
    fault: str | None = None
    detail: str = ""
    seconds: float = 0.0

    @property
    def allowed(self) -> bool:
        return self.decision == "allow" and self.fault is None


class InvalidOutput(ValueError):
    pass


def _has_control(text):
    return any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text)


def _encodable(text):
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:  # lone surrogates
        return False
    return True


def check_request(principal, action, path):
    """Return None if the request may be sent to an engine, else why not.

    The adapter checks only what makes a request unsafe to carry: types,
    sizes, control characters, and a principal that is a wildcard or empty.
    Whether the action or the path is acceptable is the engine's question,
    so that EP02's own reasons (invalid-action, invalid-path) come back.
    """
    for name, value, limit in (
        ("principal", principal, MAX_PRINCIPAL),
        ("action", action, MAX_ACTION),
        ("path", path, MAX_PATH),
    ):
        if type(value) is not str:
            return f"{name} is not a string"
        if len(value) > limit:
            return f"{name} is longer than {limit} characters"
        if _has_control(value):
            return f"{name} holds a control character"
        if not _encodable(value):
            return f"{name} is not valid Unicode"
    if principal == "" or principal.strip() != principal:
        return "principal is empty or padded"
    if principal == "*":
        return "principal is the wildcard"
    return None


def _reject_constant(name):
    raise InvalidOutput(f"non-standard JSON constant {name}")


def _no_duplicates(pairs):
    seen = {}
    for key, value in pairs:
        if key in seen:
            raise InvalidOutput(f"duplicate key {key!r}")
        seen[key] = value
    return seen


def parse_response(raw, request_id, expect):
    """Return (decision, reason) from an engine's bytes, or raise InvalidOutput."""
    if not raw.endswith(b"\n"):
        raise InvalidOutput("output does not end with a newline")
    body = raw[:-1]
    if b"\n" in body or b"\r" in body:
        raise InvalidOutput("output is not exactly one line")
    try:
        text = body.decode("utf-8", errors="strict")
    except UnicodeDecodeError as error:
        raise InvalidOutput("output is not UTF-8") from error
    if text.startswith("\ufeff"):
        raise InvalidOutput("output starts with a byte order mark")
    try:
        message = json.loads(
            text, object_pairs_hook=_no_duplicates, parse_constant=_reject_constant
        )
    except InvalidOutput:
        raise
    except ValueError as error:
        raise InvalidOutput(f"output is not JSON: {error.msg}") from error
    if type(message) is not dict:
        raise InvalidOutput("output is not a JSON object")
    if set(message) != RESPONSE_KEYS:
        raise InvalidOutput(f"keys are {sorted(message)}, not {sorted(RESPONSE_KEYS)}")
    if message["contract"] != CONTRACT:
        raise InvalidOutput("wrong contract")
    if type(message["id"]) is not str or message["id"] != request_id:
        raise InvalidOutput("response is for another request")
    engine = message["engine"]
    if type(engine) is not dict or set(engine) != ENGINE_KEYS:
        raise InvalidOutput("engine identity is malformed")
    if type(engine["name"]) is not str or type(engine["rattle"]) is not bool:
        raise InvalidOutput("engine identity has wrong types")
    if Engine(engine["name"], engine["rattle"]) != expect:
        raise InvalidOutput("engine identity is not the one expected")
    decision, reason = message["decision"], message["reason"]
    if type(decision) is not str or type(reason) is not str:
        raise InvalidOutput("decision or reason is not a string")
    if decision == "allow":
        match = RULE_REASON.match(reason)
        if not match or match.group(1) != "allow":
            raise InvalidOutput("an allow must cite an allow rule")
    elif decision == "deny":
        match = RULE_REASON.match(reason)
        if reason not in ENGINE_DENY_REASONS and not (match and match.group(1) == "deny"):
            raise InvalidOutput("a deny must give a known reason")
    else:
        raise InvalidOutput("decision is neither allow nor deny")
    return decision, reason


def _kill_group(process):
    try:
        os.killpg(process.pid, signal.SIGKILL)
    except (ProcessLookupError, PermissionError):
        pass


def _run(command, payload, timeout, max_output):
    """Run one engine process. Return (status, stdout, stderr, why, exit code).

    status is "ok", "timeout", "too-large" or "unavailable". The engine runs in
    its own process group with an almost empty environment; on timeout or
    oversized output the whole group is killed, so a child that keeps the pipe
    open cannot hold the adapter.
    """
    env = {"PATH": os.defpath, "LC_ALL": "C.UTF-8", "PYTHONIOENCODING": "utf-8"}
    try:
        process = subprocess.Popen(
            command,
            stdin=subprocess.PIPE,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            env=env,
            cwd="/",
            start_new_session=True,
            close_fds=True,
        )
    except OSError as error:
        return "unavailable", b"", b"", f"{type(error).__name__}: {error.strerror}", None
    deadline = time.monotonic() + timeout
    out, err = bytearray(), bytearray()
    status, why = "ok", ""
    selector = selectors.DefaultSelector()
    try:
        try:
            process.stdin.write(payload)
            process.stdin.close()
        except (BrokenPipeError, OSError):
            pass  # the engine closed its input early; judge it by its output
        os.set_blocking(process.stdout.fileno(), False)
        os.set_blocking(process.stderr.fileno(), False)
        selector.register(process.stdout, selectors.EVENT_READ, out)
        selector.register(process.stderr, selectors.EVENT_READ, err)
        while selector.get_map():
            left = deadline - time.monotonic()
            if left <= 0:
                status, why = "timeout", f"no complete answer within {timeout:g} s"
                break
            for key, _ in selector.select(left):
                chunk = os.read(key.fd, 65536)
                if not chunk:
                    selector.unregister(key.fileobj)
                    continue
                if key.data is out:
                    out.extend(chunk)
                    if len(out) > max_output:
                        status, why = "too-large", f"output over {max_output} bytes"
                        break
                elif len(err) < MAX_STDERR_KEPT:
                    err.extend(chunk[: MAX_STDERR_KEPT - len(err)])
            if status != "ok":
                break
        if status == "ok":
            left = max(0.0, deadline - time.monotonic())
            try:
                process.wait(timeout=left)
            except subprocess.TimeoutExpired:
                status, why = "timeout", f"engine did not exit within {timeout:g} s"
    finally:
        selector.close()
        if status != "ok" or process.poll() is None:
            _kill_group(process)
        process.wait()
        # A child may outlive the engine; the group is gone either way.
        _kill_group(process)
        process.stdout.close()
        process.stderr.close()
    return status, bytes(out), bytes(err), why, process.returncode


class DecisionEngine:
    """An external decision engine behind contract rattle-lab.decision/1."""

    def __init__(self, command, policy, expect, timeout=DEFAULT_TIMEOUT,
                 max_output=DEFAULT_MAX_OUTPUT):
        if not isinstance(expect, Engine) or not ENGINE_NAME.match(expect.name):
            raise ValueError("expect must be an Engine with a valid name")
        if not timeout > 0 or not max_output > 0:
            raise ValueError("timeout and max_output must be positive")
        self.command = None if command is None else [*command, "--policy", os.path.abspath(os.fspath(policy))]
        self.expect = expect
        self.timeout = float(timeout)
        self.max_output = int(max_output)

    def _deny(self, request_id, fault, detail, started):
        return Decision("deny", fault, request_id, self.expect, fault, detail,
                        time.monotonic() - started)

    def decide(self, principal, action, path):
        """Return a Decision. Never raises for anything the request or the engine does."""
        started = time.monotonic()
        request_id = secrets.token_hex(8)
        problem = check_request(principal, action, path)
        if problem:
            return self._deny(request_id, REQUEST_INVALID, problem, started)
        if self.command is None:
            return self._deny(request_id, ENGINE_UNAVAILABLE, "no engine is configured", started)
        payload = (
            json.dumps(
                {"contract": CONTRACT, "id": request_id, "principal": principal,
                 "action": action, "path": path},
                ensure_ascii=False,
                separators=(",", ":"),
            ).encode("utf-8")
            + b"\n"
        )
        try:
            status, out, err, why, code = _run(self.command, payload, self.timeout,
                                               self.max_output)
        except Exception as error:  # noqa: BLE001 - fail closed on anything unforeseen
            return self._deny(request_id, ENGINE_CRASHED, f"adapter error: {type(error).__name__}",
                              started)
        if status == "unavailable":
            return self._deny(request_id, ENGINE_UNAVAILABLE, why, started)
        if status == "timeout":
            return self._deny(request_id, ENGINE_TIMEOUT, why, started)
        if status == "too-large":
            return self._deny(request_id, ENGINE_INVALID_OUTPUT, why, started)
        if code != 0:
            tail = err.decode("utf-8", "replace").strip().splitlines()[-1:] or [""]
            return self._deny(request_id, ENGINE_CRASHED, f"exit status {code}: {tail[0][:200]}",
                              started)
        try:
            decision, reason = parse_response(out, request_id, self.expect)
        except InvalidOutput as error:
            return self._deny(request_id, ENGINE_INVALID_OUTPUT, str(error), started)
        return Decision(decision, reason, request_id, self.expect, None, "",
                        time.monotonic() - started)


@dataclass(frozen=True)
class Registered:
    """An engine the lab knows about, and whether it can run here."""

    key: str
    expect: Engine
    command: list | None
    status: str
    note: str = ""


def registry(root=None):
    """The engines this lab knows. Only the reference engine can run."""
    here = os.path.dirname(os.path.abspath(__file__))
    lab = os.path.dirname(here) if root is None else root
    return {
        "reference-ep02": Registered(
            "reference-ep02",
            Engine("ep02-python-reference", False),
            [sys.executable, "-I", os.path.join(lab, "backends", "reference_ep02.py")],
            "runs",
            "EP02's Python engine behind the contract. Not Rattle.",
        ),
        "rattle": Registered(
            "rattle",
            Engine("rattle-file-authz", True),
            None,
            "not-built",
            "No Rattle compiler on this host; nothing to run. Every request is denied "
            "with engine-unavailable. See backends/rattle/README.md.",
        ),
    }


def open_engine(key, policy, **options):
    entry = registry()[key]
    return DecisionEngine(entry.command, policy, entry.expect, **options)
