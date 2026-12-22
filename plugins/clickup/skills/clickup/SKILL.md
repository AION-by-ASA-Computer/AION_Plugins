---
name: clickup
description: Find, create and update ClickUp tasks, documents, comments and time entries. Use when the user mentions ClickUp, a ClickUp link, or asks about tasks, lists, sprints, assignees or tracked time that live in ClickUp.
---

# ClickUp

The `clickup` server acts as the signed-in user: it sees and changes only what they can.

## Find before you act

- Use `clickup_search` for a name or keyword, and `clickup_filter_tasks` for a list by status, assignee or date.
- Use `clickup_get_workspace_hierarchy` to find the space, folder and list. A new task needs a list.
- Turn names into people with `clickup_resolve_assignees` or `clickup_find_member_by_name`. Never guess an ID.
- Every tool accepts `workspace_id`. It is required when the user belongs to several workspaces: ask which one.

## Changes that surprise people

- `clickup_create_task` is not idempotent: a repeated call makes a second task. After an error, search before retrying.
- `clickup_add_time_entry` counts twice if repeated.
- `clickup_update_task` overwrites the fields it is given, and setting assignees replaces the whole list. Read the task
  first and send the complete new list.
- `clickup_update_document_page` replaces the whole page unless you ask it to append or prepend.
- `clickup_update_folder` can change the statuses of every list inside the folder.
- `clickup_merge_tasks` cannot be undone.
- Comments and chat messages are posted as the user and notify other people.

Show the user what you are about to write and wait for their agreement before you post comments or messages, merge or
delete tasks, or change many tasks at once with `clickup_execute_operator`.

## Limits

Each tool call counts towards a rolling 24-hour limit that depends on the plan (100 calls on the Free plan). Prefer one
filtered request to many single reads. On `RATE_LIMIT_EXCEEDED`, stop and tell the user when they can try again.

## Answer

Give the task name, status, assignee and due date, with the link. Say how many results you looked at when there are more.
