# 09 — Architecture Diagram

```mermaid
flowchart TB
  Browser[Attendee / Organizer / Administrator browser]
  Django[Django URL routing and middleware]
  Apps[Accounts · Events · Organizers · Ticketing · Payments · Attendance · Dashboard]
  DB[(PostgreSQL)]
  Stripe[Stripe Test Mode]
  Assets[Templates, CSS, JavaScript, uploaded event media]
  Browser --> Django
  Django --> Apps
  Apps --> DB
  Apps <--> Stripe
  Django --> Assets
```

Eventra is one Django deployment. Browser pages are rendered from Django templates and protected actions are validated on the server.
