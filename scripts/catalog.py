"""Builds and checks the catalog of this repository. Python standard library only.

Role: `.claude-plugin/marketplace.json` is what AION Desktop and Claude Code read to list the plugins. It is generated
from the plugin folders, so a version or a description is written in one place only.

    python scripts/catalog.py build    check the plugins, then write the catalog
    python scripts/catalog.py check    check the plugins and that the catalog is up to date (for CI)

The checks cover our own rules, stricter than the format. `claude plugin validate <folder>` covers the format itself.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
INDEX = ROOT / ".claude-plugin" / "marketplace.json"

# Ids become folder names and part of the tool names. The first four belong to AION Desktop's own plugins.
ID = re.compile(r"[a-z0-9]+(-[a-z0-9]+)*")
RESERVED = {"aion", "personal", "aion-gmail", "aion-microsoft-365"}
AUTH = {"none", "oauth", "token", "customer-app"}
# A package with its exact version, as npx and uvx write it.
PINNED = re.compile(r"[\w\]](@|==)\d+\.\d+\.\d+$")
# Longest skill description AION Desktop keeps (`MAX_DESCRIPTION_LEN` in its `skill.rs`).
MAX_SKILL_DESCRIPTION = 1024
# Well-known shapes of real credentials: a safety net, not a replacement for a secret scanner.
SECRET = re.compile(r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_\w{20,}|sk-[A-Za-z0-9_-]{20,}|xox[abprs]-[\w-]{10,}|AKIA[0-9A-Z]{16}")


def read(path):
    """The JSON object in `path`."""
    return json.loads(path.read_text(encoding="utf-8"))


def server_problems(name, server, fields):
    """Rules for one MCP server; `fields` are the keys declared in `userConfig`."""
    text = json.dumps(server)
    if "url" in server:
        if server.get("type") != "http":
            yield f"server {name}: a remote server needs \"type\": \"http\""
        # Plain http only for programs on the same computer (such as Fusion), where nothing crosses the network.
        if not server["url"].startswith(("https://", "http://127.0.0.1:")):
            yield f"server {name}: the address must use https"
    elif "command" in server:
        # A floating package version would change the code on the user's computer without a review.
        if server["command"] in ("npx", "uvx") and not any(PINNED.search(a) for a in server.get("args", [])):
            yield f"server {name}: pin the exact version of the package (name@1.2.3 or name==1.2.3)"
    else:
        yield f"server {name}: no url or command"
    # AION Desktop refuses these: they run a program or would publish a secret.
    if "headersHelper" in server or "clientSecret" in text:
        yield f"server {name}: headersHelper and clientSecret are not allowed"
    for value in [*server.get("headers", {}).values(), *server.get("env", {}).values()]:
        if value.lstrip().startswith("!"):
            yield f"server {name}: values that run a command are not allowed"
    for key in re.findall(r"\$\{user_config\.(\w+)\}", text):
        if key not in fields:
            yield f"server {name}: {key} is not declared in userConfig"


def plugin_problems(folder):
    """Everything wrong with one plugin folder, as sentences."""
    for path in folder.rglob("*"):
        if path.is_symlink():
            yield f"{path.name}: links are not allowed"
        elif path.is_file() and SECRET.search(path.read_text(encoding="utf-8", errors="ignore")):
            yield f"{path.name}: looks like it contains a credential"
    manifest, entry = read(folder / ".claude-plugin" / "plugin.json"), read(folder / "entry.json")
    if manifest.get("name") != folder.name or not ID.fullmatch(folder.name) or folder.name in RESERVED:
        yield "the name must equal the folder, be kebab-case and not be reserved"
    for key in ("displayName", "version", "description", "homepage", "license"):
        if not manifest.get(key):
            yield f"plugin.json: {key} is missing"
    for key in ("category", "docs", "serviceBy"):
        if not entry.get(key):
            yield f"entry.json: {key} is missing"
    if entry.get("auth") not in AUTH:
        yield f"entry.json: auth must be one of {sorted(AUTH)}"
    servers = folder / ".mcp.json"
    if servers.is_file():
        for name, server in read(servers)["mcpServers"].items():
            yield from server_problems(name, server, manifest.get("userConfig", {}))
    skills = sorted(folder.glob("skills/*/SKILL.md"))
    if not skills and not servers.is_file():
        yield "a plugin needs at least a server or a skill"
    for skill in skills:
        text = skill.read_text(encoding="utf-8")
        name = re.search(r"^name: (.+)$", text, re.M)
        about = re.search(r"^description: (.+)$", text, re.M)
        if not text.startswith("---\n") or not name or name[1] != skill.parent.name:
            yield f"skill {skill.parent.name}: the frontmatter name must equal the folder"
        # Unquoted YAML: a colon followed by a space makes the whole header unreadable.
        if about and ": " in about[1]:
            yield f"skill {skill.parent.name}: the description must not contain a colon followed by a space"
        if not about or len(about[1]) > MAX_SKILL_DESCRIPTION:
            yield f"skill {skill.parent.name}: the description is missing or too long"


def index_entry(folder):
    """The catalog line of one plugin. The `aion` block is ignored by Claude Code."""
    manifest, entry = read(folder / ".claude-plugin" / "plugin.json"), read(folder / "entry.json")
    return {
        "name": manifest["name"],
        "displayName": manifest["displayName"],
        "description": manifest["description"],
        "version": manifest["version"],
        "author": manifest["author"],
        "category": entry["category"],
        "homepage": manifest["homepage"],
        "tags": manifest.get("keywords", []),
        "source": f"./plugins/{folder.name}",
        "aion": {k: entry.get(k) for k in ("serviceBy", "auth", "docs", "testedOn", "description")},
    }


def main():
    """Runs the command line; returns the exit code."""
    if sys.argv[1:] not in (["build"], ["check"]):
        print(__doc__)
        return 2
    folders = sorted(p for p in (ROOT / "plugins").iterdir() if p.is_dir())
    problems = []
    for folder in folders:
        try:
            problems += [f"{folder.name}: {p}" for p in plugin_problems(folder)]
        except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
            problems.append(f"{folder.name}: cannot be read ({e!r})")
    if problems:
        print("\n".join(problems))
        return 1
    index = {
        "$schema": "https://anthropic.com/claude-code/marketplace.schema.json",
        "name": "aion-plugins",
        "description": "Plugins and MCP servers selected and configured by AION",
        "owner": {"name": "AION", "url": "https://github.com/AION-by-ASA-Computer"},
        "plugins": [index_entry(f) for f in folders],
    }
    text = json.dumps(index, indent=2, ensure_ascii=False) + "\n"
    if sys.argv[1] == "check":
        if not INDEX.is_file() or INDEX.read_text(encoding="utf-8") != text:
            print("the catalog is out of date: run `python scripts/catalog.py build`")
            return 1
    else:
        INDEX.parent.mkdir(exist_ok=True)
        INDEX.write_text(text, encoding="utf-8", newline="\n")
    print(f"{len(folders)} plugins, no problems")
    return 0


if __name__ == "__main__":
    sys.exit(main())
