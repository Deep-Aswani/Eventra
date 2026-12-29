## 

````
# PLAN.md
# Eventra — Development Roadmap

**Project:** Eventra  
**Tagline:** Discover. Book. Experience.  
**Architecture:** Modular Monolithic Django Web Application  
**Database:** PostgreSQL  
**Frontend:** Django Templates, HTML, CSS, JavaScript  
**Payment Integration:** Stripe Test Mode  

---

# 1. Development Approach

Eventra will be developed in small, sequential, testable phases.

Each phase must:

1. Have a clearly defined objective.
2. Depend on the successful completion of relevant earlier phases.
3. Modify only the files necessary for that phase.
4. Follow the approved project documentation.
5. Include appropriate tests.
6. Pass its Definition of Done before moving forward.

Do not implement multiple major phases simultaneously.

Do not skip testing simply to move faster.

## 1.1 Project Documentation

The following documents are the primary development references:

- `PRD.md` — Product requirements and approved scope.
- `TRD.md` — Technology and architecture decisions.
- `SCHEMA.md` — Database structure and application contracts.
- `FLOW.md` — Application routes and user journeys.
- `DESIGN.md` — UI/UX design system.
- `RULES.md` — AI coding guardrails.
- `PLAN.md` — Development sequence.
- `TRACKER.md` — Development progress.

## 1.2 Suggested Django Project Structure

Use the existing project structure defined in `TRD.md`.

The following structure describes the intended organization. It is not permission to rename or restructure an existing working project.

```text
Eventra/
│
├── manage.py
├── requirements.txt
├── .env.example
├── .gitignore
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── accounts/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── admin.py
│   └── tests/
│
├── organizers/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── services.py
│   └── tests/
│
├── events/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── services.py
│   └── tests/
│
├── bookings/
│   ├── models.py
│   ├── views.py
│   ├── forms.py
│   ├── urls.py
│   ├── services.py
│   └── tests/
│
├── payments/
│   ├── models.py
│   ├── views.py
│   ├── services.py
│   ├── urls.py
│   └── tests/
│
├── tickets/
│   ├── models.py
│   ├── views.py
│   ├── services.py
│   ├── urls.py
│   └── tests/
│
├── dashboard/
│   ├── views.py
│   ├── urls.py
│   └── tests/
│
├── templates/
│   ├── base.html
│   ├── includes/
│   ├── accounts/
│   ├── events/
│   ├── bookings/
│   ├── tickets/
│   ├── organizers/
│   └── dashboard/
│
├── static/
│   ├── css/
│   ├── js/
│   └── images/
│
├── media/
│
└── docs/
````

Important:

* Do not create every listed file in advance.  
* Create files when their corresponding phase requires them.  
* Follow the actual application names in the approved TRD.  
* Keep models, services, views, templates, and tests organized by responsibility.  
* Do not introduce additional frameworks or dependencies without approval.

# **2\. Phase-by-Phase Development Plan**

# **PHASE 0 — Project Inspection and Development Setup**

**Objective:** Prepare the development environment and understand the existing project before implementation.

### **Tasks**

* Inspect the repository.  
* Read all eight project documents.  
* Inspect the current Django structure, if already initialized.  
* Confirm Python and Django configuration.  
* Confirm PostgreSQL connectivity.  
* Check installed dependencies.  
* Configure environment variables.  
* Verify Git status and existing changes.

### **Files to Create or Modify**

```
requirements.txt
.env.example
.gitignore
manage.py
config/settings.py
config/urls.py
```

Only create or modify files that do not already exist or genuinely require changes.

### **Definition of Done**

* Existing project structure inspected.  
* All project documents reviewed.  
* Python environment works.  
* Django starts successfully.  
* PostgreSQL connection works.  
* Environment variables are loaded correctly.  
* `.env` is excluded from Git.  
* No secrets are committed.  
* Existing repository changes are preserved.

**Exit Condition:** The Django project starts successfully and connects to PostgreSQL.

# **PHASE 1 — Django Foundation and Shared UI**

**Objective:** Establish the application foundation and reusable visual system.

### **Tasks**

* Configure Django applications.  
* Configure templates and static files.  
* Configure media uploads.  
* Establish the shared base template.  
* Implement common navigation and layout.  
* Implement reusable buttons, cards, badges, and form styles.  
* Apply the approved Eventra design system.  
* Make the shared layout responsive.

### **Files to Create or Modify**

```
config/settings.py
config/urls.py

templates/base.html
templates/includes/navbar.html
templates/includes/footer.html

static/css/base.css
static/css/components.css
static/css/responsive.css

static/js/main.js
```

Create additional shared components only when required.

### **Definition of Done**

* Django templates render correctly.  
* Static CSS and JavaScript load.  
* Media configuration works.  
* Eventra branding is applied.  
* Approved colors and typography are used.  
* Shared navigation works.  
* Shared buttons and form styles are reusable.  
* Desktop layout works.  
* Mobile layout works.  
* No broken static or media references.

**Exit Condition:** A consistent and responsive shared UI is available for all subsequent modules.

# **PHASE 2 — Authentication and User Management**

**Objective:** Implement secure registration, login, logout, and role-based access.

### **Tasks**

* Implement attendee registration.  
* Implement organizer registration.  
* Implement login and logout.  
* Use Django authentication and sessions.  
* Implement the approved user role structure.  
* Implement role-based redirects.  
* Protect authenticated pages.  
* Restrict unauthorized access.  
* Implement profile information where required.

### **Files to Create or Modify**

```
accounts/models.py
accounts/forms.py
accounts/views.py
accounts/urls.py
accounts/admin.py

accounts/tests/test_registration.py
accounts/tests/test_login.py
accounts/tests/test_permissions.py

templates/accounts/register.html
templates/accounts/login.html
templates/accounts/profile.html

config/settings.py
config/urls.py
```

Use the approved user model and authentication strategy defined in `SCHEMA.md` and `TRD.md`.

Do not replace Django authentication with JWT.

### **Definition of Done**

* Attendee can register.  
* Organizer can register.  
* Users can log in.  
* Users can log out.  
* Passwords are securely handled by Django.  
* Sessions work correctly.  
* Role-based redirects work.  
* Protected routes reject unauthenticated users.  
* Attendees cannot access organizer functionality.  
* Organizers cannot access administrator functionality.  
* Invalid form submissions show useful errors.  
* Authentication tests pass.

**Exit Condition:** All three roles can authenticate and access only their permitted areas.

# **PHASE 3 — Organizer Profile and Event Management**

**Objective:** Allow organizers to create and manage their events.

### **Tasks**

* Implement organizer profiles.  
* Implement organizer dashboard foundation.  
* Implement event creation.  
* Implement event editing.  
* Implement event listing for organizers.  
* Implement event deletion or cancellation according to approved rules.  
* Handle event images.  
* Implement event status management.  
* Validate event ownership.  
* Implement event submission for moderation.

### **Files to Create or Modify**

```
organizers/models.py
organizers/forms.py
organizers/views.py
organizers/urls.py
organizers/services.py

events/models.py
events/forms.py
events/views.py
events/urls.py
events/services.py

organizers/tests/test_profiles.py
organizers/tests/test_dashboard.py

events/tests/test_event_creation.py
events/tests/test_event_management.py
events/tests/test_event_permissions.py

templates/organizers/dashboard.html
templates/organizers/my_events.html

templates/events/create_event.html
templates/events/edit_event.html
templates/events/manage_event.html
```

Use the exact model relationships and event statuses defined in `SCHEMA.md`.

### **Definition of Done**

* Organizer profile is associated with the correct user.  
* Organizer can access their dashboard.  
* Organizer can create an event.  
* Organizer can edit permitted event details.  
* Organizer can view their own events.  
* Event images upload correctly.  
* Required event fields are validated.  
* Event ownership is checked server-side.  
* Organizer cannot modify another organizer's event.  
* Event submission status is stored correctly.  
* Event management tests pass.

**Exit Condition:** Organizers can create and manage their own events safely.

# **PHASE 4 — Administrator Dashboard and Event Moderation**

**Objective:** Allow administrators to manage users and moderate submitted events.

### **Tasks**

* Implement administrator dashboard.  
* Implement user listing.  
* Implement user management permissions.  
* Implement event moderation queue.  
* Implement event approval.  
* Implement event rejection.  
* Record moderation actions.  
* Implement activity log viewing.

### **Files to Create or Modify**

```
dashboard/views.py
dashboard/urls.py

accounts/views.py
accounts/urls.py

events/views.py
events/services.py

events/tests/test_event_moderation.py
accounts/tests/test_user_management.py
dashboard/tests/test_admin_dashboard.py

templates/dashboard/admin_dashboard.html
templates/dashboard/users.html
templates/dashboard/event_moderation.html
templates/dashboard/activity_logs.html
```

Create or modify activity log models only if they are included in the approved `SCHEMA.md`.

### **Definition of Done**

* Only administrators can access admin pages.  
* Administrator can view the moderation queue.  
* Administrator can approve submitted events.  
* Administrator can reject submitted events.  
* Rejected events display the correct status.  
* Moderation actions are recorded where supported.  
* Administrator can view users.  
* User management respects permissions.  
* Unauthorized users cannot access admin actions.  
* Moderation tests pass.

**Exit Condition:** Event moderation and basic administration work correctly.

# **PHASE 5 — Public Event Discovery and Event Details**

**Objective:** Implement the attendee-facing event marketplace.

### **Tasks**

* Implement public event listing.  
* Display only events eligible for public discovery.  
* Implement event search.  
* Implement category filters.  
* Implement event cards.  
* Implement event detail pages.  
* Display organizer information.  
* Display date, time, venue, and ticket information.  
* Implement empty and error states.

### **Files to Create or Modify**

```
events/views.py
events/urls.py
events/services.py

events/tests/test_event_listing.py
events/tests/test_event_search.py
events/tests/test_event_details.py

templates/events/event_list.html
templates/events/event_detail.html
templates/events/includes/event_card.html
templates/events/includes/category_filters.html

static/css/events.css
static/js/events.js
```

### **Definition of Done**

* Published events appear in discovery.  
* Unpublished and rejected events are not publicly displayed.  
* Event cards show correct information.  
* Event details display correctly.  
* Search works using approved event fields.  
* Category filters work.  
* Empty search results are handled.  
* Event images display correctly.  
* Event listings are responsive.  
* Event detail links work.  
* Discovery tests pass.

**Exit Condition:** Attendees can discover events and view their complete details.

# **PHASE 6 — Ticket Categories and Inventory Management**

**Objective:** Implement ticket categories, pricing, and safe inventory handling.

### **Tasks**

* Implement ticket category management.  
* Allow organizers to configure ticket names.  
* Allow organizers to configure prices.  
* Allow organizers to configure quantities.  
* Display ticket categories on event pages.  
* Implement quantity selection.  
* Implement availability checks.  
* Implement inventory reservation logic.  
* Implement reservation expiry and release.  
* Add transaction-based inventory protection.

### **Files to Create or Modify**

```
events/models.py
events/forms.py
events/views.py
events/services.py

bookings/models.py
bookings/services.py

events/tests/test_ticket_categories.py
bookings/tests/test_inventory.py
bookings/tests/test_inventory_concurrency.py

templates/events/includes/ticket_selection.html
templates/organizers/manage_tickets.html

static/css/tickets.css
static/js/tickets.js
```

Use the inventory reservation structure and exact field names approved in `SCHEMA.md`.

### **Definition of Done**

* Organizers can configure ticket categories.  
* Ticket names and prices are validated.  
* Ticket quantities are validated.  
* Ticket categories appear on event pages.  
* Attendees can select a ticket category.  
* Quantity selection respects availability.  
* Server recalculates all inventory values.  
* Concurrent requests cannot oversell inventory.  
* Reservation expiry works.  
* Expired reservations release inventory.  
* No seat-level inventory is introduced.  
* Inventory tests pass.

**Exit Condition:** Ticket categories and inventory are reliable under normal and concurrent requests.

# **PHASE 7 — Booking System and Free Bookings**

**Objective:** Implement booking creation and confirmation for free events or free ticket categories.

### **Tasks**

* Implement booking creation.  
* Validate the selected event.  
* Validate the selected ticket category.  
* Validate quantity.  
* Calculate booking totals on the backend.  
* Create booking records.  
* Handle free booking confirmation.  
* Generate booking references.  
* Implement booking history.  
* Handle duplicate submissions.  
* Implement booking status transitions.

### **Files to Create or Modify**

```
bookings/models.py
bookings/forms.py
bookings/views.py
bookings/urls.py
bookings/services.py

bookings/tests/test_booking_creation.py
bookings/tests/test_free_bookings.py
bookings/tests/test_booking_permissions.py
bookings/tests/test_duplicate_bookings.py

templates/bookings/checkout.html
templates/bookings/confirmation.html
templates/bookings/booking_history.html
templates/bookings/booking_detail.html

config/urls.py
```

### **Definition of Done**

* Attendee can select a ticket category.  
* Backend validates event and ticket category.  
* Backend calculates the total amount.  
* Free bookings can be completed.  
* Booking references are generated correctly.  
* Booking records are stored correctly.  
* Duplicate submissions are handled safely.  
* Booking history displays the user's records.  
* Users cannot access another user's bookings.  
* Inventory is updated consistently.  
* Booking tests pass.

**Exit Condition:** Free ticket booking works from selection to confirmation.

# **PHASE 8 — Stripe Test Mode Payment Integration**

**Objective:** Implement secure paid bookings using Stripe Test Mode.

### **Tasks**

* Configure Stripe environment variables.  
* Implement backend payment session or intent creation according to the approved TRD.  
* Associate payments with bookings.  
* Calculate payment amounts server-side.  
* Implement payment initiation.  
* Implement Stripe webhook endpoint.  
* Verify webhook signatures.  
* Handle successful payments.  
* Handle failed payments.  
* Handle expired payment sessions.  
* Implement webhook idempotency.  
* Reconcile payment and inventory states safely.

### **Files to Create or Modify**

```
payments/models.py
payments/views.py
payments/services.py
payments/urls.py

bookings/models.py
bookings/services.py

config/settings.py
config/urls.py

payments/tests/test_payment_creation.py
payments/tests/test_payment_webhooks.py
payments/tests/test_payment_failures.py
payments/tests/test_webhook_idempotency.py

templates/bookings/payment_pending.html
templates/bookings/payment_success.html
templates/bookings/payment_failed.html

.env.example
```

### **Definition of Done**

* Stripe Test Mode is configured.  
* Secret keys are loaded from environment variables.  
* Payment sessions are created through the backend.  
* Payment amounts are calculated server-side.  
* Payment is associated with the correct booking.  
* Webhook signatures are verified.  
* Invalid webhook signatures are rejected.  
* Successful payment updates the booking correctly.  
* Failed payments are handled.  
* Repeated webhooks do not duplicate processing.  
* Browser redirects alone cannot confirm payment.  
* Unpaid bookings do not receive valid entry tickets.  
* Inventory remains consistent after payment failures.  
* Payment tests pass.

**Exit Condition:** Paid bookings can be completed securely in Stripe Test Mode.

# **PHASE 9 — Digital Ticket and QR Generation**

**Objective:** Generate digital tickets for confirmed bookings.

### **Tasks**

* Implement ticket generation.  
* Generate unique ticket identifiers.  
* Generate QR codes on the backend.  
* Associate tickets with confirmed bookings.  
* Implement ticket details page.  
* Implement attendee ticket history.  
* Implement ticket download.  
* Display event and attendee information.  
* Handle ticket status changes.

### **Files to Create or Modify**

```
tickets/models.py
tickets/views.py
tickets/urls.py
tickets/services.py

bookings/services.py

tickets/tests/test_ticket_generation.py
tickets/tests/test_ticket_access.py
tickets/tests/test_ticket_status.py

templates/tickets/ticket_detail.html
templates/tickets/ticket_card.html
templates/tickets/ticket_download.html

static/css/tickets.css
```

### **Definition of Done**

* Tickets are generated only for eligible confirmed bookings.  
* Each ticket has a unique identifier.  
* QR code is generated successfully.  
* QR code contains no unnecessary personal information.  
* Ticket is associated with the correct booking.  
* Ticket displays event details.  
* Ticket displays attendee details.  
* Ticket displays booking reference.  
* Attendees can access their own tickets.  
* Attendees cannot access another user's tickets.  
* Ticket download works.  
* Ticket generation tests pass.

**Exit Condition:** Confirmed bookings produce accessible digital QR tickets.

# **PHASE 10 — QR Scanning and Attendance Verification**

**Objective:** Allow organizers to scan and validate tickets at event entrances.

### **Tasks**

* Implement browser camera access.  
* Implement QR scanning interface.  
* Decode QR identifiers.  
* Send identifiers to the backend.  
* Validate ticket authenticity.  
* Validate booking confirmation.  
* Validate event association.  
* Detect already-used tickets.  
* Implement manual Booking ID lookup.  
* Record successful check-ins.  
* Protect against duplicate and concurrent check-ins.

### **Files to Create or Modify**

```
tickets/views.py
tickets/urls.py
tickets/services.py

tickets/tests/test_qr_validation.py
tickets/tests/test_attendance.py
tickets/tests/test_duplicate_checkin.py
tickets/tests/test_concurrent_checkin.py

templates/tickets/scanner.html
templates/tickets/verification_result.html

static/js/qr_scanner.js
static/css/scanner.css

config/urls.py
```

Use the QR scanning library and browser integration approved by the project requirements. Do not install another package without approval.

### **Definition of Done**

* Authorized organizer can open the scanner.  
* Camera permission is handled.  
* QR code can be scanned.  
* Scanned identifier reaches the backend.  
* Valid ticket is accepted.  
* Invalid ticket is rejected.  
* Wrong-event ticket is rejected.  
* Unconfirmed booking is rejected.  
* Already-used ticket is rejected.  
* Successful check-in is recorded.  
* Manual Booking ID lookup works.  
* Duplicate check-in is prevented.  
* Concurrent scans cannot approve the same ticket twice.  
* Scanner tests pass.

**Exit Condition:** Organizers can reliably verify tickets and record attendance.

# **PHASE 11 — Organizer Dashboard Completion**

**Objective:** Complete the organizer dashboard using actual event, booking, revenue, and attendance data.

### **Tasks**

* Implement dashboard statistics.  
* Display total revenue where applicable.  
* Display tickets sold.  
* Display active events.  
* Implement ticket sales overview.  
* Display organizer event list.  
* Complete attendee management.  
* Implement attendee search and filters.  
* Display check-in information.  
* Apply responsive dashboard layouts.

### **Files to Create or Modify**

```
dashboard/views.py
dashboard/urls.py

organizers/views.py
organizers/services.py

bookings/services.py
tickets/services.py
payments/services.py

dashboard/tests/test_organizer_statistics.py
dashboard/tests/test_organizer_attendees.py

templates/organizers/dashboard.html
templates/organizers/my_events.html
templates/organizers/attendees.html
templates/organizers/analytics.html

static/css/dashboard.css
static/js/dashboard.js
```

### **Definition of Done**

* Dashboard statistics use actual backend data.  
* Ticket sales are calculated correctly.  
* Revenue reflects verified successful payments.  
* Organizer sees only their own events.  
* Attendee list displays correct records.  
* Attendee search works.  
* Check-in status is accurate.  
* Empty states are handled.  
* Dashboard charts use real data.  
* Dashboard is responsive.  
* Dashboard tests pass.

**Exit Condition:** Organizers can manage events and monitor their performance.

# **PHASE 12 — Administrator Dashboard Completion**

**Objective:** Complete platform-level administration and monitoring.

### **Tasks**

* Complete platform overview.  
* Display total events.  
* Display total users.  
* Display relevant revenue metrics where supported.  
* Complete event moderation queue.  
* Complete user management.  
* Complete activity logs.  
* Enforce administrator-only access.  
* Apply responsive layouts.

### **Files to Create or Modify**

```
dashboard/views.py
dashboard/urls.py

accounts/views.py
events/services.py

dashboard/tests/test_platform_statistics.py
dashboard/tests/test_admin_permissions.py
dashboard/tests/test_activity_logs.py

templates/dashboard/admin_dashboard.html
templates/dashboard/users.html
templates/dashboard/event_moderation.html
templates/dashboard/activity_logs.html

static/css/dashboard.css
static/js/dashboard.js
```

### **Definition of Done**

* Administrator dashboard displays actual platform data.  
* User management works.  
* Event moderation works.  
* Activity logs display supported records.  
* Administrative permissions are enforced.  
* Unauthorized users are rejected.  
* Dashboard empty and error states work.  
* Dashboard is responsive.  
* Administrator tests pass.

**Exit Condition:** All approved administrative functions are operational.

# **PHASE 13 — UI/UX Completion and Responsive Polish**

**Objective:** Bring all pages into visual alignment with `DESIGN.md`.

### **Tasks**

* Review attendee pages.  
* Review organizer pages.  
* Review administrator pages.  
* Check colors and typography.  
* Check spacing and border radius.  
* Improve responsive layouts.  
* Check navigation consistency.  
* Improve loading states.  
* Improve empty states.  
* Improve error messages.  
* Improve form feedback.  
* Check accessibility.  
* Remove visual inconsistencies.

### **Files to Create or Modify**

```
templates/base.html
templates/includes/

templates/accounts/
templates/events/
templates/bookings/
templates/tickets/
templates/organizers/
templates/dashboard/

static/css/base.css
static/css/components.css
static/css/responsive.css
static/css/events.css
static/css/tickets.css
static/css/dashboard.css

static/js/main.js
static/js/events.js
static/js/tickets.js
static/js/dashboard.js
```

Modify only files that require visual or interaction improvements.

### **Definition of Done**

* All pages follow the approved color palette.  
* Typography is consistent.  
* Buttons have consistent states.  
* Forms have consistent validation feedback.  
* Event cards match the design brief.  
* Digital ticket matches the design brief.  
* Organizer dashboard matches the design brief.  
* Admin dashboard matches the design brief.  
* Mobile navigation works.  
* No horizontal overflow.  
* Loading, empty, and error states are present.  
* Keyboard navigation is usable.  
* Visual checks pass on mobile, tablet, and desktop.

**Exit Condition:** The complete application has a consistent and responsive user experience.

# **PHASE 14 — Integration, Security, and End-to-End Testing**

**Objective:** Verify that all modules work together as one complete application.

### **Tasks**

* Test attendee registration and authentication.  
* Test organizer registration and authentication.  
* Test event creation and moderation.  
* Test public event discovery.  
* Test ticket category selection.  
* Test free booking.  
* Test paid booking.  
* Test Stripe webhook handling.  
* Test digital ticket generation.  
* Test QR scanning.  
* Test attendance recording.  
* Test administrator permissions.  
* Test organizer data isolation.  
* Test database integrity.  
* Test concurrent inventory operations.  
* Review security configuration.  
* Fix integration issues.

### **Files to Create or Modify**

```
accounts/tests/
organizers/tests/
events/tests/
bookings/tests/
payments/tests/
tickets/tests/
dashboard/tests/

config/settings.py
config/urls.py

requirements.txt
.env.example
```

Create integration tests in the existing test organization rather than introducing an unnecessary new testing framework.

### **Definition of Done**

* Complete attendee journey works.  
* Complete organizer journey works.  
* Complete administrator journey works.  
* Free booking works.  
* Paid booking works in Stripe Test Mode.  
* Payment verification works.  
* QR ticket generation works.  
* QR verification works.  
* Attendance is recorded correctly.  
* Role-based permissions work.  
* Organizer data is isolated.  
* Inventory concurrency tests pass.  
* Duplicate payment processing is prevented.  
* Duplicate check-in is prevented.  
* No critical integration errors remain.  
* Relevant automated tests pass.

**Exit Condition:** All major user journeys work together without critical failures.

# **PHASE 15 — Deployment Preparation and Final Release**

**Objective:** Prepare Eventra for a controlled deployment.

### **Tasks**

* Review production settings.  
* Configure environment variables.  
* Configure PostgreSQL for deployment.  
* Configure static file handling.  
* Configure media storage.  
* Configure HTTPS and secure cookies.  
* Configure allowed hosts.  
* Configure Stripe webhook endpoint for the deployed environment.  
* Review database migrations.  
* Verify error handling and logging.  
* Perform final smoke tests.  
* Prepare deployment documentation.

### **Files to Create or Modify**

```
config/settings.py
config/urls.py

requirements.txt
.env.example
.gitignore

README.md
```

Add deployment-specific configuration files only if required by the selected hosting platform and approved by the project owner.

### **Definition of Done**

* Production configuration is separated from development settings.  
* No secrets are committed.  
* PostgreSQL deployment configuration works.  
* Static files are served correctly.  
* Media handling works.  
* HTTPS-related settings are configured.  
* Stripe webhook configuration is verified.  
* Migrations apply successfully.  
* Application starts in the deployment environment.  
* Critical user journeys pass smoke tests.  
* Setup and deployment instructions are documented.

**Exit Condition:** Eventra is ready for the approved deployment environment.

# **3\. Development Rules**

These rules apply to every phase.

1. Complete phases sequentially unless a dependency requires a different approved order.  
2. Do not begin the next major phase until the current phase passes its Definition of Done.  
3. Keep all changes focused on the current phase.  
4. Read the relevant documentation before implementation.  
5. Follow the approved project architecture.  
6. Do not introduce unapproved packages.  
7. Do not make silent database changes.  
8. Update `SCHEMA.md` whenever an approved schema change is made.  
9. Update other documentation when implementation changes affect it.  
10. Test backend logic independently of the frontend.  
11. Handle loading, empty, error, and success states.  
12. Never use hardcoded values as substitutes for real application data.  
13. Preserve existing working functionality.  
14. Update `TRACKER.md` after completing a task.  
15. Report incomplete work honestly.

# **4\. V1 Scope Protection**

The following are not part of Eventra V1:

* Interactive seat maps.  
* Individual seat selection.  
* Seat-level locking.  
* Companion/showmate profiles.  
* Companion requests.  
* Matchmaking.  
* Advanced social networking.  
* Multi-college networking.  
* Advanced crowd management.  
* External notification infrastructure.  
* Unapproved payment providers.  
* Unapproved frontend frameworks.

Do not add these features during implementation without explicit approval.

Eventra V1 uses ticket-category inventory, temporary inventory reservations where required, digital QR tickets, and backend attendance verification.

# **5\. Final Completion Criteria**

Eventra V1 can be considered functionally complete when:

* All required phases are completed.  
* Attendees can register and log in.  
* Organizers can register and manage their own events.  
* Administrators can moderate events and manage users.  
* Attendees can discover published events.  
* Ticket categories and inventory work correctly.  
* Free bookings work.  
* Paid bookings work using Stripe Test Mode.  
* Payment webhooks are verified.  
* Confirmed bookings generate digital QR tickets.  
* Organizers can scan and validate tickets.  
* Attendance is recorded correctly.  
* Organizer dashboards show actual data.  
* Administrator dashboards show actual data.  
* All major pages are responsive.  
* Security and permission checks are implemented.  
* Important automated tests pass.  
* Documentation matches the implementation.  
* No known critical bugs remain.

**Final Goal: Build a secure, responsive, maintainable, and fully functional Eventra V1 without unnecessary complexity or unapproved features.**