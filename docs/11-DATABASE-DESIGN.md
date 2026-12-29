# 11 — Database Design

The Django ORM schema uses a relational database. Its core entities include users, organizer profiles, events, ticket categories, inventory reservations, bookings, payments, tickets, attendance records, and administrative activity records. Foreign keys and database constraints protect ownership, capacity, booking, and check-in relationships.

PostgreSQL is the deployment target. Django migrations define schema changes. The complete field-level design and integrity rules are in [SCHEMA.md](SCHEMA.md).
