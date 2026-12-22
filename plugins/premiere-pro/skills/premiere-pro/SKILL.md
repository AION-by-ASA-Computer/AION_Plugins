---
name: premiere-pro
description: Inspect and edit projects and sequences in Adobe Premiere Pro. Use when the user asks to cut, order, title or export a video in Premiere.
---

# Adobe Premiere Pro

The `premiere-pro` server drives the copy of Adobe Premiere Pro open on this computer.

## Before you start

- Premiere Pro must be open with a project, and the bridge started from Window, Extensions, "Premiere Pro MCP".
- The bridge is installed once with `npx -y adobe-premiere-pro-mcp@1.3.0 --install-cep` in a terminal.
- Run `verify_premiere_connection` first. Then find the right tool with `search_tools`.
- If the server does not answer, check these points with the user before you try again.

## Working

- Duplicate the sequence and work on the copy.
- Describe the cuts with timecodes before you apply a long series of changes.
- Work in small steps and check the result after each one.
- Save under a new name. Never overwrite or close the user's file without an explicit request.

## Answer

Say what you created or changed, with the main dimensions and the path of any file you saved.
