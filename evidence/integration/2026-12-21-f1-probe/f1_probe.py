"""F1 probe: does the EP03 MCP server let bob read /projects/ALPHA/plan.md (denied as alpha by rule 6)?
Runs the real server on a copy of its sandbox, once on the given parent folder."""
import json, os, shutil, sys, tempfile
lab, parent_dir = sys.argv[1], sys.argv[2]
sys.path.insert(0, os.path.join(lab, "tests"))
import mcp_client as m
parent = tempfile.mkdtemp(prefix="ep03-f1-", dir=parent_dir)
root = os.path.join(parent, "sandbox")
shutil.copytree(os.path.join(m.FIXTURES, "sandbox"), root, symlinks=True)
try:
    for path in ["/projects/alpha/plan.md", "/projects/ALPHA/plan.md", "/projects/alpha./plan.md"]:
        s = m.StdioServer(root, token=m.test_token("bob"))
        try:
            r = s.tool("read_file", path=path)
        except Exception as e:  # the client raises on a JSON-RPC error
            r = {"error": str(e)[:160]}
        finally:
            s.close()
        text = json.dumps(r)
        print(f"{path}\t{'CONTENT RETURNED' if 'isError' in text and '\"isError\": false' in text else ''}\t{text[:220]}")
finally:
    shutil.rmtree(parent)
