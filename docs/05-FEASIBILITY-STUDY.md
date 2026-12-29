# 05 — Feasibility Study

## Technical
The existing implementation uses established Django components for authentication, forms, ORM persistence, templates, and security middleware. Stripe Test Mode and browser QR scanning support a demonstrable end-to-end workflow.

## Operational
Attendees use the public site and their accounts. Organizers work through role-restricted dashboards and event check-in screens. Administrators moderate events and manage platform activity.

## Economic
The application uses open-source Python dependencies. Hosting and managed PostgreSQL costs depend on the selected provider and plan. Stripe Test Mode does not process real payments.

## Constraints
Production operation requires secure environment variables, PostgreSQL, HTTPS, and durable storage for uploaded media. The current deployment manifest is a starting configuration and does not provision durable media storage.
