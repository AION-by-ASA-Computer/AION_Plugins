---
name: todoist
description: Read, plan, create, complete and reschedule Todoist tasks and projects. Use when the user mentions Todoist, their to-do list, or asks what is due, overdue or done in Todoist.
---

# Todoist

The `todoist` server works on the account of the signed-in user.

## Reading

- For "today", "overdue" or a period, look tasks up by date. For a topic, search tasks. For the whole picture, ask for
  the overview first.
- For work already finished, look up completed tasks: they do not appear among the active ones.

## Writing

- Find the project and the section before you add a task there. If the name matches more than one, ask.
- Write dates as the user says them ("every Monday at 9"), and repeat the date you understood in the answer.
- To move a date, reschedule the task instead of rewriting its due date: a recurring task must keep its rule.
- Complete a task only when the user says it is done. Completing and deleting are different: never delete to tidy up.
- Before you add, move or delete several tasks together, show the list and wait for the user's agreement.
- Shared projects notify other people when a task is assigned.

## Answer

Group tasks by day or by project, overdue first. Keep one line per task: title, date, project.
