# 08 — Users of the System

## Attendee
Can browse published events, manage their profile, book available tickets, and view confirmed tickets.

## Organizer
Can create and manage their own events and ticket categories, review registrations, and check in attendees for owned events.

## Administrator
Can review events, manage user accounts, and access administrative activity information.

Authorization is enforced by Django views and server-side role checks. See [PRD.md](PRD.md) for the detailed permission matrix.
