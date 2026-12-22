---
name: calendly
description: Look up Calendly events, invitees, availability and event types, and create booking links. Use when the user mentions Calendly, a calendly.com link, or asks who booked a meeting with them or wants to send a booking link.
---

# Calendly

The `calendly` server works on the account of the signed-in user.

## Reading

- Start with `users-get_current_user`: other tools need the user or the organization it returns.
- Use `meetings-list_events` for appointments in a period, then `meetings-list_event_invitees` for who takes part.
- Use `event_types-list_event_types` for what can be booked, then `event_types-list_event_type_available_times` for free
  slots.
- Always state the time zone of the times you report.

## Writing

- To let someone choose a time, prefer `scheduling_links-create_single_use_scheduling_link`: it books nothing.
- `meetings-create_invitee` books a real meeting and `meetings-cancel_event` cancels one, and other people are involved.
  Repeat who, when and which event type, and wait for the user's agreement.
- `contacts-delete_contact` is permanent.

## When something is missing

Routing forms need the Teams plan or higher. Meeting recaps need Notetaker in the user's plan. If a tool reports that a
feature is not available, say so instead of trying other tools.
