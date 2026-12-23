# AION Plugins

Plugins and MCP servers selected and configured by AION, for [AION Desktop](https://github.com/AION-by-ASA-Computer/AION_Desktop).
The format is the one of Claude plugins, so the catalog also works in Claude Code.

| Plugin | Service | Server by | Runs on | Access | Tested in AION Desktop |
|---|---|---|---|---|---|
| `autocad` | AutoCAD | U-C4N (community) | This computer (uv) | None | Not yet |
| `autodesk-fusion` | Autodesk Fusion | Autodesk | This computer (the program itself) | None | Not yet |
| `aws` | AWS | Amazon Web Services | Vendor | Account sign-in | Not yet |
| `blender` | Blender | ahujasid (community) | This computer (uv) | None | Not yet |
| `calendly` | Calendly | Calendly | Vendor | Account sign-in | Not yet |
| `clickup` | ClickUp | ClickUp | Vendor | Account sign-in | Not yet |
| `databricks-sql` | Databricks SQL | Databricks | Vendor | Key, token or password | Not yet |
| `deepwiki` | DeepWiki | Cognition | Vendor | None | Not yet |
| `fatture-in-cloud` | Fatture in Cloud (TeamSystem) | Mediaform (community) | This computer (uv) | Key, token or password | Not yet |
| `file-server` | File server and NAS | Model Context Protocol | This computer (Node.js) | None | Not yet |
| `fireflies` | Fireflies | Fireflies.ai | Vendor | Account sign-in | Not yet |
| `freecad` | FreeCAD | neka-nat (community) | This computer (uv) | None | Not yet |
| `freshdesk` | Freshdesk | Freshworks | Vendor | Key, token or password | Not yet |
| `github` | GitHub | GitHub | Vendor | Key, token or password | Not yet |
| `google-workspace` | Google Workspace | taylorwilsdon (community) | This computer (uv) | App created by your administrator | Not yet |
| `ibm-i` | IBM i (AS/400) | IBM | This computer (Node.js) | Key, token or password | Not yet |
| `mysql` | MySQL | Bytebase | This computer (Node.js) | Key, token or password | Not yet |
| `odoo` | Odoo | ivnvxd (community) | This computer (uv) | Key, token or password | Not yet |
| `postgresql` | PostgreSQL | Bytebase | This computer (Node.js) | Key, token or password | Not yet |
| `power-bi` | Power BI | Microsoft | This computer (Node.js) | None | Not yet |
| `premiere-pro` | Adobe Premiere Pro | hetpatel-11 (community) | This computer (Node.js) | None | Not yet |
| `salesforce` | Salesforce | Salesforce | Vendor | App created by your administrator | Not yet |
| `solidworks` | SOLIDWORKS | hjbaard (community) | This computer (uv) | None | Not yet |
| `sql-server` | SQL Server | Bytebase | This computer (Node.js) | Key, token or password | Not yet |
| `todoist` | Todoist | Doist | Vendor | Account sign-in | Not yet |
| `trello` | Trello | Atlassian | Vendor | Account sign-in | Not yet |

"Server by" says who writes the program that is contacted or run. Those marked "community" are independent open source
projects, not made by the company that owns the product. The version is fixed in `.mcp.json`: read what changed before you
raise it. None of these plugins is made or endorsed by the companies named.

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
