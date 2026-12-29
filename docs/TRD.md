

````
# Eventra — Technical Requirements Document (TRD)

**Project Name:** Eventra
**Tagline:** Discover. Book. Experience.
**Document:** Technical Requirements Document
**Version:** 1.0
**Project Stage:** MCA Capstone Project – Phase 1

---

# 1. Confirmed Tech Stack & Versions

## 1.1 Technology Overview

Eventra will follow a traditional Django-based web application architecture.

The frontend will use HTML, CSS, and JavaScript. Django will handle backend processing, authentication, business logic, and server-side rendering. PostgreSQL will serve as the primary relational database.

The application will be organized into modular Django apps to keep different functionalities separated and maintainable.

### Confirmed Technology Stack

| Layer | Technology | Purpose |
|---|---|---|
| Backend | Python | Core programming language |
| Web Framework | Django | Backend framework and application logic |
| Frontend | HTML5 | Page structure |
| Styling | CSS3 | Layout and visual design |
| Client-side Logic | JavaScript | Interactive functionality |
| Database | PostgreSQL | Relational data storage |
| Authentication | Django Authentication | User authentication and permissions |
| Session Management | Django Sessions | Maintaining authenticated user sessions |
| Image Processing | Pillow | Image validation and processing |
| QR Generation | Python `qrcode` library | Generating digital ticket QR codes |
| QR Scanning | Browser-based JavaScript | Scanning QR codes |
| Payment Gateway | Stripe API | Test-mode payment processing |
| Version Control | Git | Source code version control |
| Repository Hosting | GitHub | Collaboration and code management |

### Important Architecture Decisions

- Use Django's built-in authentication system.
- Use session-based authentication instead of JWT.
- Use Django templates for rendering frontend pages.
- Use PostgreSQL as the primary database.
- Use Django ORM for database operations.
- Use Stripe Test Mode for payment demonstrations.
- Generate QR codes on the backend.
- Perform QR ticket verification through backend APIs or Django views.
- Keep the application as a modular monolithic Django project.

Do not introduce React, Next.js, Tailwind CSS, JWT, Razorpay, or microservices without explicit approval.

## 1.2 Version Requirements

The project should use stable, compatible versions of the technologies.

The following are recommended version targets, not claims about versions already installed in the development environment.

| Technology | Version Requirement |
|---|---|
| Python | 3.12.x |
| Django | 5.2 LTS |
| PostgreSQL | 16.x |
| Pillow | Latest compatible stable release |
| qrcode | Latest compatible stable release |
| Stripe Python SDK | Latest compatible stable release |
| JavaScript | ES6+ |
| HTML | HTML5 |
| CSS | CSS3 |
| Git | Current stable release |

### Version Management Rules

1. Check the installed software versions before starting development.
2. Confirm compatibility between Python, Django, PostgreSQL, and third-party packages.
3. Pin actual installed dependency versions in `requirements.txt`.
4. Do not upgrade dependencies unnecessarily during development.
5. Keep the development and deployment environments consistent.
6. Document any version changes.

Use `requirements.txt` to maintain Python dependencies.

Example:

```txt
Django==5.2
psycopg[binary]
Pillow
qrcode[pil]
stripe
python-dotenv
````

The final dependency file must contain exact tested versions rather than unpinned examples.

# **2\. Project Folder & File Structure**

## **2.1 Architecture Approach**

Eventra will use a modular monolithic architecture.

This means all major functionalities will exist within one Django project, but each major feature will be organized into its own Django application.

The architecture should separate:

* Authentication and user management.  
* Organizer management.  
* Event discovery and event management.  
* Ticket categories.  
* Booking and payments.  
* Digital tickets and QR verification.  
* Attendance tracking.  
* Administrative operations.

Each Django app should have its own models, views, URLs, forms, templates, and related business logic where appropriate.

## **2.2 Proposed Project Structure**

```
eventra/
│
├── manage.py
├── requirements.txt
├── .env
├── .env.example
├── .gitignore
├── README.md
│
├── config/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── apps/
│   │
│   ├── accounts/
│   │   ├── migrations/
│   │   ├── templates/
│   │   │   └── accounts/
│   │   ├── static/
│   │   │   └── accounts/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── tests.py
│   │
│   ├── organizers/
│   │   ├── migrations/
│   │   ├── templates/
│   │   │   └── organizers/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── tests.py
│   │
│   ├── events/
│   │   ├── migrations/
│   │   ├── templates/
│   │   │   └── events/
│   │   ├── static/
│   │   │   └── events/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── forms.py
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── tests.py
│   │
│   ├── ticketing/
│   │   ├── migrations/
│   │   ├── templates/
│   │   │   └── ticketing/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── services.py
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── tests.py
│   │
│   ├── payments/
│   │   ├── migrations/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── services.py
│   │   ├── webhooks.py
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── tests.py
│   │
│   ├── attendance/
│   │   ├── migrations/
│   │   ├── templates/
│   │   │   └── attendance/
│   │   ├── static/
│   │   │   └── attendance/
│   │   ├── models.py
│   │   ├── views.py
│   │   ├── services.py
│   │   ├── urls.py
│   │   ├── admin.py
│   │   └── tests.py
│   │
│   └── dashboard/
│       ├── migrations/
│       ├── templates/
│       │   └── dashboard/
│       ├── models.py
│       ├── views.py
│       ├── urls.py
│       ├── admin.py
│       └── tests.py
│
├── templates/
│   ├── base.html
│   ├── includes/
│   │   ├── navbar.html
│   │   ├── footer.html
│   │   └── messages.html
│   ├── home.html
│   └── errors/
│       ├── 403.html
│       ├── 404.html
│       └── 500.html
│
├── static/
│   ├── css/
│   │   ├── style.css
│   │   ├── components.css
│   │   └── responsive.css
│   ├── js/
│   │   ├── main.js
│   │   ├── booking.js
│   │   └── scanner.js
│   ├── images/
│   └── icons/
│
├── media/
│   ├── event_banners/
│   └── qr_codes/
│
└── docs/
    ├── PRD.md
    ├── TRD.md
    ├── database-design.md
    └── API-documentation.md
```

This is the proposed logical structure. The actual project may adjust filenames and app boundaries during implementation, provided the separation of responsibilities is maintained.

## **2.3 Django Application Responsibilities**

### **accounts/**

Responsible for authentication and user management.

Main responsibilities:

* User registration.  
* Login and logout.  
* User roles.  
* Profile management.  
* Session management.  
* Access control.

### **organizers/**

Responsible for organizer-specific information.

Main responsibilities:

* Organizer profiles.  
* Organization information.  
* Organizer account relationships.  
* Organizer-specific permissions.

### **events/**

Responsible for event creation and discovery.

Main responsibilities:

* Event creation and editing.  
* Event descriptions and images.  
* Event categories.  
* Venue and scheduling information.  
* Event publication status.  
* Event search and filtering.

### **ticketing/**

Responsible for ticket categories, bookings, and digital tickets.

Main responsibilities:

* Ticket category management.  
* Ticket availability.  
* Booking creation.  
* Booking status management.  
* Unique booking identifiers.  
* Digital ticket generation.  
* QR code generation.

### **payments/**

Responsible for payment gateway communication.

Main responsibilities:

* Stripe checkout session creation.  
* Payment status verification.  
* Webhook processing.  
* Payment record management.  
* Failed payment handling.

### **attendance/**

Responsible for event entry verification.

Main responsibilities:

* QR code scanning interface support.  
* Ticket verification.  
* Duplicate check-in prevention.  
* Manual Booking ID lookup.  
* Attendance recording.

### **dashboard/**

Responsible for dashboard-level views and summaries.

Main responsibilities:

* Organizer dashboard.  
* Administrator dashboard.  
* Platform statistics.  
* Event and registration summaries.  
* Administrative overview.

The dashboard app should consume data from the relevant apps instead of duplicating their business logic.

## **2.4 Shared Application Rules**

* Use Django's shared `base.html` template for consistent layouts.  
* Keep reusable components inside `templates/includes/`.  
* Keep shared styles in the root static directory.  
* Keep app-specific JavaScript and CSS inside the relevant app where appropriate.  
* Keep payment and booking business logic in service functions rather than placing everything inside views.  
* Use Django forms or ModelForms for form validation.  
* Use Django migrations for database schema changes.  
* Keep secrets and environment-specific settings outside source control.  
* Use Django's built-in admin where it is useful, alongside the custom administrator dashboard.

# **3\. Third-Party Integrations & APIs**

## **3.1 Authentication & Authorization**

**Technology:** Django Authentication System

Eventra will use Django's built-in authentication and session framework.

No separate authentication provider is required for V1.

### **Implementation Requirements**

* Use Django's password hashing system.  
* Maintain authenticated sessions.  
* Use login-required protection for restricted views.  
* Implement role-based permission checks.  
* Validate permissions on the server.  
* Protect sensitive forms against CSRF attacks.  
* Use secure session and cookie settings in deployment.

### **Authentication Flow**

1. User submits login credentials.  
2. Django validates the credentials.  
3. A valid user is authenticated.  
4. Django creates or updates the authenticated session.  
5. The application redirects the user to the appropriate interface based on their role.  
6. Protected pages verify the user's authentication and permissions.

### **Important**

Do not introduce Firebase Authentication, Auth0, JWT, or another authentication provider unless the architecture is explicitly changed.

## **3.2 Payment Integration**

**Provider:** Stripe

**Mode:** Test Mode

**Python Package:** `stripe`

Stripe will handle paid ticket checkout.

### **Required Functionality**

* Create checkout sessions through the Django backend.  
* Pass the booking and payment information to Stripe.  
* Redirect attendees to Stripe Checkout.  
* Process successful and failed payment outcomes.  
* Verify payment status through trusted server-side information.  
* Process Stripe webhooks where required.  
* Update the booking and payment records after verification.

### **Payment Flow**

```
Attendee Selects Ticket
          |
          v
Create Pending Booking
          |
          v
Create Stripe Checkout Session
          |
          v
Redirect to Stripe Checkout
          |
          v
Attendee Completes Payment
          |
          v
Stripe Sends Payment Event
          |
          v
Backend Verifies Payment
          |
          v
Update Payment Status
          |
          v
Confirm Booking
          |
          v
Generate Digital Ticket + QR
```

### **Security Requirements**

* Keep Stripe secret keys in environment variables.  
* Never expose secret keys in frontend JavaScript.  
* Verify webhook signatures.  
* Do not trust the checkout success redirect alone.  
* Use Stripe's payment identifiers to avoid duplicate payment processing.  
* Issue confirmed paid tickets only after verified payment success.

### **Environment Variables**

```
STRIPE_PUBLIC_KEY=
STRIPE_SECRET_KEY=
STRIPE_WEBHOOK_SECRET=
```

Use Stripe's test keys during development.

## **3.3 QR Code Generation**

**Technology:** Python `qrcode` library

**Image Processing:** Pillow

QR codes will be generated on the backend after a booking has been confirmed.

### **Implementation Requirements**

* Generate a unique identifier for each ticket.  
* Generate a QR code containing a secure ticket reference or verification token.  
* Store the generated QR image or generate it when needed.  
* Associate the QR code with the relevant ticket record.  
* Avoid embedding sensitive personal information directly in the QR code.  
* Verify scanned ticket information through the backend.

### **QR Code Flow**

```
Confirmed Booking
       |
       v
Create Ticket Record
       |
       v
Generate Unique Ticket Token
       |
       v
Generate QR Code
       |
       v
Store Ticket Reference
       |
       v
Display QR on Digital Ticket
```

The QR code should not independently determine whether a ticket is valid. The backend database remains the source of truth.

## **3.4 QR Code Scanning**

**Technology:** Browser-based JavaScript QR scanning.

The scanner will use the device camera through browser-supported camera APIs.

A JavaScript QR scanning library may be used to simplify camera access and QR decoding.

**Library selection:** `html5-qrcode` is a possible implementation choice, subject to compatibility testing and approval.

### **Implementation Requirements**

* Request camera permission from the browser.  
* Display the camera scanning interface.  
* Decode the QR code.  
* Send the scanned ticket reference to the Django backend.  
* Verify the ticket on the server.  
* Display the verification result.  
* Stop or pause scanning when appropriate.  
* Handle camera permission denial and unsupported devices.

### **Verification Response**

The backend should return a structured result indicating:

* Valid ticket.  
* Invalid ticket.  
* Already-used ticket.  
* Ticket associated with a different event.  
* Unconfirmed booking.

The frontend should display the appropriate result without making the validity decision itself.

## **3.5 Image & Media Management**

**Technology:** Pillow and Django File Storage

Eventra will use Django's file upload and media management functionality.

### **Supported Media**

* Event banner images.  
* Event cover images.  
* Organizer-related images where required.  
* Generated QR code images.

### **Implementation Requirements**

* Validate uploaded file types.  
* Set reasonable file-size limits.  
* Validate image dimensions where appropriate.  
* Process images using Pillow.  
* Use Django's media storage configuration.  
* Keep uploaded files separate from static application assets.

### **Storage Configuration**

During local development:

```
media/
    event_banners/
    qr_codes/
```

For deployment, media storage may use the server's configured persistent storage.

External cloud storage is not required for V1 unless the deployment environment requires it.

## **3.6 Notifications**

No external notification provider has been confirmed for Eventra V1.

### **V1 Approach**

Use Django's built-in messages framework for immediate application feedback, such as:

* Registration successful.  
* Login successful.  
* Event created.  
* Booking confirmed.  
* Payment failed.  
* Ticket verification successful.  
* Invalid QR code.

The application can also display booking and event information through the attendee dashboard.

### **Not Included in V1**

* SMS notifications.  
* WhatsApp notifications.  
* Push notifications.  
* Automated marketing emails.  
* Scheduled reminder campaigns.  
* External notification services.

Do not integrate SendGrid, Twilio, Firebase Cloud Messaging, or similar services without approval.

## **3.7 Maps and Location Services**

Eventra will store and display event venue information.

A third-party maps integration has not been confirmed for V1.

The initial implementation should support:

* Venue name.  
* Venue address.  
* City or location information.

Interactive maps and navigation integrations are optional future enhancements.

## **3.8 API Integration Principles**

All third-party integrations must follow these rules:

1. Keep API credentials in environment variables.  
2. Never expose secret keys in frontend code.  
3. Perform sensitive operations on the backend.  
4. Validate all external responses.  
5. Handle network and API failures gracefully.  
6. Log relevant errors without exposing secrets.  
7. Avoid unnecessary external dependencies.  
8. Keep integration logic separated from presentation logic.

# **4\. Concurrency & State Management**

## **4.1 Overview**

Eventra must handle multiple attendees attempting to book tickets at the same time.

The application must prevent:

* Overbooking.  
* Duplicate booking confirmation.  
* Duplicate payment processing.  
* Multiple successful check-ins for one ticket.  
* Inconsistent ticket availability.  
* Incorrect booking states after payment failures.

PostgreSQL transactions and Django ORM will be used to protect critical operations.

Redis, WebSockets, and additional real-time infrastructure are not required for the current V1 architecture.

## **4.2 Database Transactions**

**Technology:** Django ORM \+ PostgreSQL

Use Django's `transaction.atomic()` for operations that must succeed or fail together.

Examples include:

* Creating a booking.  
* Reserving ticket inventory.  
* Updating ticket quantities.  
* Confirming payment.  
* Generating ticket records.  
* Recording attendance.

### **Example**

```
from django.db import transaction

with transaction.atomic():
    # Lock the relevant ticket category.
    # Verify available quantity.
    # Create or update the booking.
    # Update reserved inventory.
    pass
```

The actual business logic should be implemented in dedicated service functions.

If an operation fails, the transaction should roll back to prevent partially updated records.

## **4.3 Ticket Inventory & Race Conditions**

### **Problem**

Suppose an event has only 10 tickets remaining.

Two or more attendees may attempt to book those tickets simultaneously.

If the application checks availability without database-level protection, multiple requests could read the same available quantity and create bookings that exceed the inventory.

This is a race condition.

### **Required Solution**

Use PostgreSQL row-level locking through Django's `select_for_update()` inside an atomic transaction.

### **Booking Process**

1. Attendee selects a ticket category.  
2. Backend starts a database transaction.  
3. Backend locks the relevant ticket category row.  
4. Backend checks the available inventory.  
5. If sufficient inventory exists, the requested quantity is reserved.  
6. A pending booking is created.  
7. The transaction is committed.  
8. If inventory is insufficient, the booking request is rejected.

### **Example**

```
from django.db import transaction
from django.db.models import F

with transaction.atomic():

    ticket_type = (
        TicketType.objects
        .select_for_update()
        .get(id=ticket_type_id)
    )

    if ticket_type.quantity_available < requested_quantity:
        raise ValueError("Not enough tickets available.")

    ticket_type.quantity_available = (
        F("quantity_available") - requested_quantity
    )

    ticket_type.save(update_fields=["quantity_available"])
```

The final implementation must ensure that the booking record and inventory update happen inside the same transaction.

### **Important**

* Always lock the inventory row before checking availability.  
* Never rely only on frontend availability information.  
* Never perform the availability check and inventory update as unrelated database operations.  
* Use database constraints where appropriate.  
* Handle transaction failures gracefully.

## **4.4 Temporary Ticket Reservation During Checkout**

A temporary reservation may be used to prevent tickets from being oversold while an attendee completes payment.

This is an inventory hold, not a seat reservation.

**Important:** Eventra V1 does not include interactive seating maps or seat-level reservations. Therefore, temporary seat locking is not applicable. Only ticket quantity reservation is relevant.

### **Proposed Reservation Strategy**

Use a database-backed temporary hold system.

When an attendee starts a paid booking:

1. Lock the relevant ticket inventory row.  
2. Check available quantity.  
3. Create a pending booking.  
4. Reserve the requested ticket quantity.  
5. Set an expiration timestamp for the reservation.  
6. Commit the transaction.  
7. Start the Stripe checkout process.  
8. Confirm the booking after verified payment success.  
9. Release the reserved quantity if the payment fails or the hold expires.

### **Reservation States**

| State | Description |
| ----- | ----- |
| Pending | Booking created and awaiting payment |
| Confirmed | Payment verified and booking completed |
| Failed | Payment unsuccessful |
| Expired | Temporary reservation expired |
| Cancelled | Booking cancelled where supported |

### **Reservation Expiration**

A configurable reservation period should be used.

For example, a temporary hold may expire after 10 minutes.

The exact duration should be configurable rather than hardcoded throughout the application.

### **Expired Reservation Handling**

When a reservation expires:

* Confirm that the booking is still pending.  
* Confirm that the hold has actually expired.  
* Mark the booking as expired.  
* Release its reserved inventory.  
* Prevent a late payment response from incorrectly confirming an expired booking.

A scheduled cleanup process or an on-demand expiration check can be used.

For the initial implementation, a management command or a controlled cleanup task is sufficient. A separate task queue is not required.

### **Inventory Accounting**

The implementation must distinguish between:

* Available quantity.  
* Reserved quantity.  
* Confirmed/sold quantity.

The database design must define how these values are represented and updated consistently.

One possible approach is to store total ticket quantity and calculate available inventory from confirmed bookings and active reservations. Another is to maintain explicit inventory counters with transaction-protected updates.

Whichever approach is selected, it must prevent the same reservation from being deducted or released more than once.

## **4.5 Payment Concurrency & Duplicate Webhooks**

Stripe may send the same webhook event more than once.

The backend must therefore process payment events idempotently.

### **Required Handling**

* Store the Stripe event identifier.  
* Check whether the event has already been processed.  
* Avoid processing the same successful payment twice.  
* Confirm that the booking is still eligible for confirmation.  
* Prevent duplicate ticket generation.  
* Ensure inventory is not deducted twice.  
* Handle late payment events after a reservation expires.

### **Important Rule**

A successful browser redirect is not sufficient proof of payment.

The backend must verify the payment using trusted Stripe information, such as a verified webhook event and the associated payment/session record.

If payment succeeds after the reservation has expired, the system must not silently oversell tickets. It should follow an explicit reconciliation process, such as attempting a safe reallocation if inventory remains or marking the payment for administrative review.

## **4.6 Duplicate QR Check-In Prevention**

The QR verification process must prevent the same ticket from being used for multiple successful entries.

### **Verification Process**

1. Organizer scans a QR code.  
2. Frontend sends the ticket identifier to Django.  
3. Backend starts a database transaction.  
4. Backend locks the relevant ticket record.  
5. Backend checks ticket validity.  
6. Backend checks booking confirmation.  
7. Backend checks whether the ticket is already used.  
8. If valid and unused, attendance is recorded.  
9. The ticket is marked as used.  
10. The transaction is committed.

### **Expected Results**

| Ticket Condition | Backend Result |
| ----- | ----- |
| Valid and unused | Successful check-in |
| Invalid identifier | Invalid ticket |
| Already checked in | Already used |
| Unconfirmed booking | Invalid/unconfirmed |
| Wrong event | Event mismatch |

The check-in operation must be atomic so that two simultaneous scans cannot both successfully use the same ticket.

## **4.7 State Management**

Eventra will use server-side state management for critical application data.

### **Server-Side State**

The following information must be maintained in the database:

* User accounts and roles.  
* Organizer information.  
* Event information.  
* Ticket inventory.  
* Booking records.  
* Payment status.  
* Ticket verification status.  
* Attendance records.

The database is the source of truth for all important application states.

### **Session State**

Django sessions will maintain authenticated user information between requests.

Session data should not be used as the primary storage for:

* Ticket availability.  
* Booking confirmation.  
* Payment status.  
* Attendance records.

These values must be stored and verified through the database.

### **Frontend State**

JavaScript may manage temporary interface states such as:

* Selected ticket category.  
* Selected quantity.  
* Form validation feedback.  
* Loading indicators.  
* QR scanner status.  
* Payment redirection state.  
* Success and error messages.

Frontend state must never override authoritative backend booking or payment information.

## **4.8 Real-Time Updates**

Real-time WebSocket functionality is not part of the confirmed V1 architecture.

The initial implementation will use normal HTTP requests and database-backed updates.

### **Recommended V1 Approach**

* Fetch updated ticket availability when the event page loads.  
* Revalidate inventory when a booking is submitted.  
* Refresh dashboard information when required.  
* Update attendance counts after successful check-in.  
* Use lightweight JavaScript polling only where a live-looking update is genuinely needed.

### **Future Possibility**

If Eventra later requires real-time attendee counts, live ticket availability, or instant dashboard updates across multiple users, Django Channels and WebSockets may be evaluated.

Redis may also be considered as a channel layer or caching service at that stage.

Neither Django Channels nor Redis should be introduced into V1 without a clear requirement.

# **5\. Security & Data Protection Requirements**

## **5.1 Authentication Security**

* Use Django's password hashing.  
* Protect authenticated routes.  
* Enforce role-based permissions.  
* Use secure session handling.  
* Prevent unauthorized dashboard access.  
* Configure session expiry appropriately.

## **5.2 Database Security**

* Use parameterized ORM queries.  
* Avoid raw SQL unless necessary.  
* Validate user input.  
* Apply database constraints.  
* Use transactions for critical operations.  
* Restrict access to production database credentials.

## **5.3 Payment Security**

* Keep Stripe secret keys server-side.  
* Verify webhook signatures.  
* Never trust frontend payment status.  
* Avoid storing sensitive card information.  
* Use Stripe Checkout for payment handling.

## **5.4 QR Ticket Security**

* Use unique, difficult-to-guess ticket identifiers or secure tokens.  
* Avoid exposing sensitive attendee information in QR codes.  
* Verify tickets through the backend.  
* Restrict scanning to authorized organizers.  
* Prevent duplicate check-ins through database transactions.

## **5.5 File Upload Security**

* Validate uploaded file types.  
* Set file-size restrictions.  
* Process images safely.  
* Generate safe filenames.  
* Avoid executing uploaded files.  
* Keep user-uploaded media separate from application code.

## **5.6 Environment Variables**

Sensitive configuration must be stored in environment variables.

Example `.env`:

```
DEBUG=True
SECRET_KEY=
DATABASE_URL=

STRIPE_PUBLIC_KEY=
STRIPE_SECRET_KEY=
STRIPE_WEBHOOK_SECRET=
```

The `.env` file must never be committed to GitHub.

A `.env.example` file should contain placeholder values for other developers.

# **6\. Architecture & Data Flow**

## **6.1 High-Level Architecture**

```
             USERS
               |
               v
       HTML / CSS / JavaScript
               |
               v
        Django Web Application
               |
     +---------+----------+
     |         |          |
     v         v          v
 Authentication Events  Ticketing
     |         |          |
     +---------+----------+
               |
               v
         Django ORM
               |
               v
          PostgreSQL
               |
       +-------+--------+
       |                |
       v                v
    Stripe API       QR System
    Payments         Generation
```

## **6.2 Request Processing**

A typical request follows this process:

1. Browser sends an HTTP request.  
2. Django receives the request through URL routing.  
3. Middleware handles sessions, security, and other request processing.  
4. The appropriate view processes the request.  
5. Business logic accesses the database through Django ORM.  
6. The view returns a rendered template or structured response.  
7. Browser updates the interface.

## **6.3 Booking Data Flow**

```
Attendee
   |
   v
Select Ticket
   |
   v
Django Backend
   |
   v
Check Inventory
   |
   v
Create Pending Booking
   |
   v
Payment Processing (if paid)
   |
   v
Verify Payment
   |
   v
Confirm Booking
   |
   v
Generate Ticket
   |
   v
Generate QR Code
   |
   v
Display Digital Ticket
```

## **6.4 Ticket Verification Data Flow**

```
Organizer
   |
   v
Open QR Scanner
   |
   v
Scan Attendee QR
   |
   v
Send Ticket Reference
   |
   v
Django Backend
   |
   v
Verify Ticket in Database
   |
   v
Check Booking Status
   |
   v
Check Previous Check-In
   |
   v
Record Attendance
   |
   v
Display Verification Result
```

# **7\. Development & Deployment Requirements**

## **7.1 Development Environment**

The development environment should include:

* Python.  
* Django.  
* PostgreSQL.  
* Git.  
* GitHub.  
* A code editor such as VS Code.  
* A browser for testing.  
* Stripe Test Mode credentials.

## **7.2 Git & Collaboration**

The project should use a single GitHub repository.

Recommended workflow:

* `main`: stable project version.  
* Feature branches: individual module development.  
* Pull requests: integration of completed features.  
* Regular commits: meaningful development milestones.

Example branch names:

```
feature/authentication
feature/event-management
feature/event-discovery
feature/booking
feature/payments
feature/qr-verification
feature/admin-dashboard
```

Developers should avoid directly modifying another member's module without coordination.

Database changes must be communicated to the team before integration.

## **7.3 Testing Requirements**

The following areas must be tested:

**Authentication**

* Registration.  
* Login and logout.  
* Role-based access.  
* Unauthorized access prevention.

**Event Management**

* Event creation.  
* Event editing.  
* Event publication status.  
* Event ownership permissions.

**Ticketing**

* Ticket category creation.  
* Inventory validation.  
* Booking creation.  
* Prevention of overbooking.

**Payments**

* Successful test payment.  
* Failed payment.  
* Duplicate webhook handling.  
* Payment verification.

**QR Verification**

* Valid ticket.  
* Invalid ticket.  
* Already-used ticket.  
* Wrong-event ticket.  
* Simultaneous scan attempts.

**Security**

* Unauthorized access.  
* Invalid form submissions.  
* CSRF protection.  
* File upload validation.

## **7.4 Deployment**

The application should be deployable to a hosting environment that supports Python and Django.

Deployment requirements:

* Production settings separated from development settings.  
* `DEBUG=False` in production.  
* Secure environment variables.  
* PostgreSQL database configuration.  
* Static file collection.  
* Persistent media storage.  
* HTTPS enabled.  
* Proper allowed-host configuration.  
* Database migrations applied during deployment.

The final hosting provider is not yet confirmed.

# **8\. Technical Constraints & Implementation Rules**

1. Maintain a modular monolithic Django architecture.  
2. Use Django templates instead of introducing a separate frontend framework.  
3. Use PostgreSQL for persistent application data.  
4. Use Django ORM for normal database operations.  
5. Use database transactions for booking, payment confirmation, and attendance operations.  
6. Use row-level locking to protect ticket inventory.  
7. Use idempotent payment processing to handle duplicate webhook events.  
8. Verify QR tickets on the backend.  
9. Use Django sessions for authentication.  
10. Keep third-party API credentials in environment variables.  
11. Do not add Redis, Celery, WebSockets, or microservices without approval.  
12. Do not implement seat-level locking because seat selection is outside V1 scope.  
13. Do not introduce additional payment or notification providers without approval.  
14. Keep the codebase modular, readable, and documented.  
15. Follow the PRD as the source of truth for product functionality.

# **Final Technical Definition**

Eventra will be developed as a modular monolithic Django web application using Python, PostgreSQL, HTML5, CSS3, and JavaScript.

The backend will manage authentication, event operations, booking logic, payment verification, digital ticket generation, and attendance records.

PostgreSQL transactions and row-level locking will protect ticket inventory and prevent duplicate operations. Stripe Test Mode will handle paid checkout, while the Python QR library and browser-based JavaScript scanner will support digital ticket generation and verification.

The V1 architecture will prioritize reliability, maintainability, security, and a working end-to-end event booking experience without unnecessary infrastructure.

**Core Architecture:**

Django \+ PostgreSQL \+ Django Templates \+ JavaScript \+ Stripe Test Mode \+ QR Ticketing

**Core Processing Flow:**

Discover → Book → Reserve Inventory → Verify Payment → Generate QR Ticket → Verify Entry → Record Attendance

```

### A few important technical decisions

Before using this as the final implementation reference, keep these distinctions in mind:

1. **Versions:** Python 3.12, Django 5.2 LTS, and PostgreSQL 16 are proposed targets. They should be checked against your actual development environment and pinned dependencies.
2. **Temporary reservation:** Eventra needs temporary ticket inventory holds for paid checkout, not seat locking. There is no seat-selection feature in the agreed V1 scope.
3. **Real-time functionality:** Basic HTTP requests and database updates are sufficient initially. WebSockets and Redis would add complexity without being necessary for the current requirements.
4. **Notifications:** No external notification provider has been confirmed. The document does not assume email, SMS, or WhatsApp integration.
5. **Database:** The four-entity ER diagram needs to be expanded to support bookings, payments, tickets, and attendance before those modules are implemented.

**Next document:** `File 3 — DATABASE.md`, covering the complete database schema, entities, attributes, relationships, constraints, and indexes.
```

