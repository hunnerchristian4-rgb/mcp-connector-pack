#!/usr/bin/env python3
"""Merge mcp-pack.json into Claude Desktop config. Usage:
  python3 install-mcp-pack.py           # keyless servers only
  python3 install-mcp-pack.py --all     # include REPLACE_WITH_KEY ones too
"""
import json, shutil, sys, pathlib, datetime

cfg_path = pathlib.Path.home() / "Library/Application Support/Claude/claude_desktop_config.json"
pack = json.loads((pathlib.Path(__file__).parent / "mcp-pack.json").read_text())
cfg = json.loads(cfg_path.read_text()) if cfg_path.exists() else {}
servers = cfg.setdefault("mcpServers", {})
include_keyed = "--all" in sys.argv
added, skipped = [], []
for name, spec in pack.items():
    if name in servers:
        skipped.append(f"{name} (already installed)"); continue
    if not include_keyed and "REPLACE_" in json.dumps(spec):
        skipped.append(f"{name} (needs API key — rerun with --all after editing mcp-pack.json)"); continue
    servers[name] = spec; added.append(name)
if cfg_path.exists():
    bak = cfg_path.with_suffix(f".backup-{datetime.datetime.now():%Y%m%d%H%M%S}.json")
    shutil.copy(cfg_path, bak); print("backup:", bak)
cfg_path.parent.mkdir(parents=True, exist_ok=True)
cfg_path.write_text(json.dumps(cfg, indent=2))
print("added:", ", ".join(added) or "none")
print("skipped:", "; ".join(skipped) or "none")
print("Now fully quit + reopen Claude. Servers download on first use (npx/uvx/docker).")
