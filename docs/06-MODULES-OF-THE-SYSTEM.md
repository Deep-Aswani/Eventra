# 06 — Modules of the System

| Django module | Responsibility |
|---|---|
| `accounts` | Registration, login, profiles, and role-aware dashboards |
| `organizers` | Organizer events, ticket categories, registrations, sales, and attendance views |
| `events` | Public home, event listing, search/filter, and event details |
| `ticketing` | Reservations, bookings, ticket records, and attendee ticket pages |
| `payments` | Stripe checkout return handling and signed webhooks |
| `attendance` | Organizer QR and manual ticket verification |
| `dashboard` | Administrator user management, event moderation, and activity logs |

Application code is under [`backend/src/apps`](../backend/src/apps).
