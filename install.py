#!/usr/bin/env python3
import json,pathlib,shutil,sys,datetime
target=sys.argv[1] if len(sys.argv)>1 else "claude"
pack=json.loads((pathlib.Path(__file__).parent/"mcp-pack.json").read_text())
paths={"claude":pathlib.Path.home()/"Library/Application Support/Claude/claude_desktop_config.json","gemini":pathlib.Path.home()/".gemini/settings.json","claude-code":pathlib.Path.home()/".claude.json"}
if target=="codex":
 p=pathlib.Path.home()/".codex/config.toml"; t=p.read_text() if p.exists() else ""
 for n,s in pack.items():
  if "REPLACE_" in json.dumps(s) and "--all" not in sys.argv: continue
  if f"[mcp_servers.{n}]" not in t: t+=f"\n[mcp_servers.{n}]\ncommand={json.dumps(s['command'])}\nargs={json.dumps(s.get('args',[]))}\n"
 p.parent.mkdir(parents=True,exist_ok=True); p.write_text(t); print("codex updated"); raise SystemExit
p=paths[target]; d=json.loads(p.read_text()) if p.exists() else {}
if p.exists(): shutil.copy(p,str(p)+".bak-"+datetime.datetime.now().strftime("%Y%m%d%H%M%S"))
for n,s in pack.items():
 if "REPLACE_" in json.dumps(s) and "--all" not in sys.argv: continue
 d.setdefault("mcpServers",{}).setdefault(n,s)
p.parent.mkdir(parents=True,exist_ok=True); p.write_text(json.dumps(d,indent=2)); print(target,"updated, restart app")
