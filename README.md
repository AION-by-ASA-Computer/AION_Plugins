# AION Plugins

Plugins and MCP servers selected and configured by AION, for [AION Desktop](https://github.com/AION-by-ASA-Computer/AION_Desktop).
The format is the one of Claude plugins, so the catalog also works in Claude Code.

| Plugin | Service | Access | Login tested in AION Desktop |
|---|---|---|---|
| `calendly` | Appointments and booking links | Calendly account | Not yet |
| `clickup` | Tasks, documents, time tracking | ClickUp account | Not yet |
| `deepwiki` | Questions about public GitHub repositories | None | No login needed |
| `fireflies` | Meeting transcripts and summaries | Fireflies account | Not yet |
| `github` | Repositories, issues, pull requests | Personal access token | Not yet |
| `todoist` | Tasks and projects | Todoist account | Not yet |

The servers are run by the companies that own the services. These plugins are not made or endorsed by them.

## Structure of a plugin

```text
plugins/<id>/
  .claude-plugin/plugin.json   name, version, description, settings asked to the user (`userConfig`)
  .mcp.json                    the MCP server
  skills/<name>/SKILL.md       teaches the agent how to use the service well
  entry.json                   data for the catalog: category, access, vendor documentation, Italian description
```

`.claude-plugin/marketplace.json` is generated. Never edit it by hand.

## Add or change a plugin

1. Copy the folder of a similar plugin and change it. Take the server address from the vendor's own documentation and
   put the link in `docs` in `entry.json`.
2. Increase `version` in `plugin.json` at every change.
3. Run `python scripts/catalog.py build`, then `claude plugin validate plugins/<id>`.
4. Import the folder in AION Desktop, sign in and try one reading request. Then write the date in `testedOn`.

Never commit keys, tokens or client secrets: what the user has to type is a `userConfig` field with `"sensitive": true`.

## License

Apache-2.0, see [LICENSE](LICENSE). Names and trademarks belong to their owners.
