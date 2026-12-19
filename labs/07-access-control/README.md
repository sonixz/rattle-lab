# Lab 07 · Access control

A proof shows that code meets its contract. It cannot show that the contract says what you meant. Upstream's threat model is explicit that, even with a correct trusted base, you still need to review contracts and specifications yourself. This lab trains that review on a classic case: role-based access control. You will write a policy as a specification, attach it to code through contracts, and then hunt for contracts that are provable yet wrong. This lab is original: no dedicated upstream example was identified for it at the pinned revision, so all code here is the lab's own sketch.

## Status

| Check                                | Status     | Evidence or reason                                                                   |
| ------------------------------------ | ---------- | ------------------------------------------------------------------------------------ |
| Lesson text                          | `outlined` | This page                                                                            |
| Policy crate built and checked       | `not_run`  | No Rattle toolchain on the maintainer host (see [Lab 00](../00-toolchain/README.md)) |
| Weak-contract demonstration recorded | `not_run`  | Same reason                                                                          |

## Prerequisites

- [Lab 05 · A counter and its invariants](../05-counter-invariants/README.md)
- [Lab 06 · A verified state machine](../06-state-machine/README.md) helps: it introduces separate specs.

## Learning objectives

After this lab you can:

- Write a small role-based policy as a specification.
- Write contracts that bind an authorisation function to that policy in both directions.
- Find a contract that a correct-looking proof satisfies but that does not enforce the policy.
- Describe, using upstream's threat model, what a reviewer must still read in a verified program.

## Key ideas

**A policy is a specification.** "Viewers may read, editors may read and write, admins may do everything" is a relation between roles and actions. Written in `specs/`, it is short, reviewable and separate from the code that enforces it.

**Both directions matter.** "If access is granted, the policy allows it" prevents over-granting. "If the policy allows it, access is granted" prevents over-denying. A security review usually cares most about the first; a product owner about the second. A contract that states neither proves nothing about access at all.

**Provable is not sufficient.** If the `ensures` is weak, the checker accepts weak code. Proofs cannot contain holes or add axioms, so the checker cannot be cheated by the proof; but it can be pointed at the wrong target by the contract.

**What a reviewer reads.** Upstream's guide says that to learn what a crate promises you read its contracts, its `specs/`, what they import and its Bazel file. That is the review surface. The proofs are the checker's job.

## Where trust sits

```mermaid
---
title: What the checker covers and what the reviewer covers
---
flowchart LR
  intent["What the organisation means"] -->|"human review"| policy["Policy in specs/"]
  policy -->|"human review"| contract["Contract of can_access"]
  contract -->|"checked by AnTT"| code["Code of can_access"]
  code --> callers["Callers rely on the contract"]
```

_Scope: one authorisation function and its policy, in this lab's example. Last reviewed: 2026-12-19._ Only the last arrow is covered by the checker. The two arrows on the left are where access-control bugs survive verification, which is why this lab is about reading, not proving. Left out: the trusted base below the checker (front end, AnTT, machine model), covered in lab 00 and the [concepts](../../docs/concepts.md).

## Worked explanation

The policy, in the lab's own AnTT-like notation:

_Sketch, not compiled or checked._

```text
data Role   = Viewer | Editor | Admin
data Action = Read | Write | Delete

Permits : Role → Action → Bool
Permits Viewer Read   = true
Permits Editor Read   = true
Permits Editor Write  = true
Permits Admin  _      = true
Permits _      _      = false
```

A contract that binds the code to the policy in both directions:

_Sketch, not compiled or checked._

```rust
#[total]
pub fn can_access(role: Role, action: Action) -> bool
    ensures { result ≡ specs.Permits role action }
{
    match (role, action) {
        (Role::Admin, _) => true,
        (Role::Editor, Action::Read) | (Role::Editor, Action::Write) => true,
        (Role::Viewer, Action::Read) => true,
        _ => false,
    }
}
```

Now three weaker contracts that a proof could satisfy. Each is a review finding:

| Contract                                                | Provable by                        | What it fails to say                   |
| ------------------------------------------------------- | ---------------------------------- | -------------------------------------- |
| no `ensures` at all                                     | any body                           | Anything about access. Only safety.    |
| `ensures { result ≡ true → specs.Permits role action }` | a body that always returns `false` | That allowed actions are ever granted. |
| `ensures { specs.Permits role action → result ≡ true }` | a body that always returns `true`  | That forbidden actions are refused.    |

The second is "safe but useless"; the third is a security hole that verification would not flag.

## Exercises

1. **Warm-up.** Read the policy aloud. Which role-action pairs are denied?
2. **Core.** For each weak contract in the table, write the simplest body that satisfies it. Which of these bodies would pass a code review that only looked at the proofs?
3. **Core.** Add a rule: editors may delete only their own documents. What new argument does `can_access` need, and how do the policy and the contract change?
4. **Stretch.** Combine with lab 06: only editors may `submit`, only admins may `approve` and `publish`. Write the `requires` of `step` that enforces both the transition rule and the role rule.

## What "verified" would mean here

For this lab to become `measured`, a later loop must record in `evidence/`:

- the policy crate (spec, code, proofs) in this repository, adapted to the real syntax;
- the build command and its full output, with exit status 0 and the axiom list;
- the same crate with the third, weak contract and an always-`true` body, also building: the recorded evidence that verification alone does not catch the hole;
- a short review note explaining which contract a reviewer should accept.

## Common pitfalls

- **Reviewing proofs instead of contracts.** The checker reviews proofs; you review contracts and specs.
- **One-directional contracts.** Decide which direction you need, and usually state both.
- **A policy hidden in code.** If the rule only lives in a `match`, there is nothing independent to check it against.
- **Trusting names.** A spec called `Permits` can say anything. Read its definition.

## Read upstream

There is no dedicated upstream example for this lab. The building blocks come from:

- [Threat model](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/THREAT_MODEL.md): you still review contracts and specifications
- [A guide to Rattle](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/docs/GUIDE.md): setting up a crate; contracts
- [The contract reference](https://github.com/anthropics/rattle/blob/3237c1496bb7566637d2bacf51c67d8c984d4e56/rattle/compiler/proving/statements/README.md)

---

← previous [Lab 06 · A verified state machine](../06-state-machine/README.md) · Index: [all labs](../README.md) · next → [Lab 08 · Rust, side by side](../08-rust-comparison/README.md)
