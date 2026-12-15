#!/usr/bin/env python3
"""Checks the package before a build or merge. Exits 1 with a list of problems.

- plugin.json and mcp.json parse; version is MAJOR.MINOR.PATCH; listing text fits OpenAI's limits.
- assets/logo.png is a square PNG of at least 48x48 pixels.
- Every tool named in the skills and the reviewer test cases (each name in tools_triggered
  exactly) is in references/tool-stage-map.json
  (refresh that file with scripts/update-tool-map.py when the server's tools change).
- No demo video link or Google Drive link is committed.
"""

import json
import re
import struct
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
VERBS = (
    "list|get|create|add|update|remove|pause|resume|upload|search|research|discover|select|check|"
    "analyze|detect|find|optimize|forecast|duplicate|connect|sync|submit|compare|scan|explain|set|"
    "link|unlink|browse"
)
TOOL = re.compile(rf"\b(?:{VERBS})_[a-z0-9]+(?:_[a-z0-9]+)*\b")
LIMITS = {"displayName": 30, "shortDescription": 30, "longDescription": 4000}

problems: list[str] = []


def load(name: str):
    try:
        return json.loads((ROOT / name).read_text())
    except (OSError, ValueError) as exc:
        problems.append(f"{name}: {exc}")
        return None


plugin = load("plugin.json")
mcp = load("mcp.json")
tool_map = load("references/tool-stage-map.json")

if plugin:
    if not re.fullmatch(r"\d+\.\d+\.\d+", str(plugin.get("version", ""))):
        problems.append("plugin.json: version must be MAJOR.MINOR.PATCH")
    openai = plugin.get("extensions", {}).get("com.openai", {})
    interface = openai.get("interface", {})
    for key, limit in LIMITS.items():
        if len(interface.get(key, "")) > limit:
            problems.append(f"plugin.json: {key} is over {limit} characters")
    if "demo_recording_url" in openai.get("review", {}):
        problems.append("plugin.json: remove demo_recording_url; the build adds it")
    logo = ROOT / interface.get("logo", "assets/logo.png")
    try:
        head = logo.read_bytes()[:24]
        if head[:8] != b"\x89PNG\r\n\x1a\n":
            problems.append(f"{logo.name}: not a PNG")
        else:
            width, height = struct.unpack(">II", head[16:24])
            if width != height or width < 48:
                problems.append(f"{logo.name}: must be square and at least 48x48 ({width}x{height})")
    except OSError as exc:
        problems.append(f"logo: {exc}")

if mcp:
    for name, server in mcp.get("mcpServers", {}).items():
        if not str(server.get("url", "")).startswith("https://"):
            problems.append(f"mcp.json: {name} url must be https")

known = {t["tool"] for t in (tool_map or {}).get("tools", [])}
if tool_map and len(known) != len(tool_map["tools"]):
    problems.append("references/tool-stage-map.json: duplicate tool names")

if plugin and known:
    cases = plugin.get("extensions", {}).get("com.openai", {}).get("review", {})
    for case in cases.get("test_cases", {}).get("positive", []):
        for name in filter(None, (n.strip() for n in case.get("tools_triggered", "").split(","))):
            if name not in known:
                problems.append(f"plugin.json: test case tool {name} is not in the tool map")

texts = [p for p in sorted((ROOT / "skills").glob("*/SKILL.md"))] + [ROOT / "plugin.json"]
for path in texts:
    text = path.read_text()
    rel = path.relative_to(ROOT)
    if "drive.google" in text:
        problems.append(f"{rel}: contains a Google Drive link")
    for number, line in enumerate(text.splitlines(), 1):
        for name in sorted(set(TOOL.findall(line))):
            if known and name not in known:
                problems.append(f"{rel}:{number}: {name} is not in the tool map")

if problems:
    print("Package check failed:", *problems, sep="\n  ")
    sys.exit(1)
print(f"Package check passed: {len(known)} tools, {len(texts) - 1} skills.")
