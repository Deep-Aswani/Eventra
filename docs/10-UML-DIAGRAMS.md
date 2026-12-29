# 10 — UML Diagrams

## Use cases

```mermaid
flowchart LR
  Attendee --> Discover[Discover events]
  Attendee --> Book[Book tickets]
  Attendee --> Ticket[View digital tickets]
  Organizer --> Manage[Manage own events and ticket categories]
  Organizer --> Checkin[Verify ticket and record attendance]
  Admin[Administrator] --> Moderate[Moderate events and manage users]
```

## Core domain relationships

```mermaid
erDiagram
  USER ||--o| ORGANIZER_PROFILE : has
  USER ||--o{ EVENT : organizes
  EVENT ||--o{ TICKET_CATEGORY : offers
  USER ||--o{ BOOKING : places
  EVENT ||--o{ BOOKING : receives
  BOOKING ||--|{ TICKET : contains
  BOOKING ||--o| PAYMENT : may_have
  TICKET ||--o| ATTENDANCE_RECORD : checked_in
```

For exact fields and constraints, see [SCHEMA.md](SCHEMA.md).
