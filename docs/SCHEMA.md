

````
# Eventra — Database Schema & API Contracts

**File:** SCHEMA.md  
**Project:** Eventra  
**Tagline:** Discover. Book. Experience.  
**Version:** 1.0  
**Database:** PostgreSQL 16.x (target)  
**Backend:** Python + Django 5.2 LTS (target)  
**Architecture:** Modular Monolithic Django Application  

---

# 1. Database Architecture Overview

## 1.1 Database Design Goals

The Eventra database must support the complete V1 event lifecycle:

1. User registration and authentication.
2. Organizer profile management.
3. Event creation and moderation.
4. Ticket category management.
5. Free and paid ticket bookings.
6. Temporary ticket inventory reservations.
7. Stripe payment processing.
8. Digital ticket generation.
9. QR-based ticket verification.
10. Attendance recording.
11. Administrator activity monitoring.

The database must maintain data consistency, enforce relationships, prevent overbooking, and prevent duplicate ticket check-ins.

## 1.2 Database Technology

- PostgreSQL is the primary relational database.
- Django ORM is used for database operations.
- Django migrations manage schema changes.
- Foreign keys maintain relational integrity.
- Database constraints enforce important business rules.
- Transactions and row-level locks protect concurrent operations.

## 1.3 Entity Overview

The database contains the following primary tables:

| Table | Purpose |
|---|---|
| users | User accounts and authentication |
| organizer_profiles | Organizer-specific information |
| events | Event information and publication status |
| ticket_types | Ticket categories and inventory |
| bookings | Attendee booking records |
| inventory_reservations | Temporary ticket inventory holds |
| payments | Payment transaction records |
| payment_webhook_events | Stripe webhook idempotency |
| tickets | Individual digital tickets and QR identifiers |
| attendance_records | Event check-in records |
| activity_logs | Important administrative and platform actions |

Django's built-in authentication and permission tables may also be created through migrations.

## 1.4 Relationship Overview

```text
USER
 |
 | 1 : 0..1
 v
ORGANIZER_PROFILE
 |
 | 1 : MANY
 v
EVENT
 |
 | 1 : MANY
 v
TICKET_TYPE
 |
 | 1 : MANY
 v
BOOKING
 |
 | 1 : MANY
 +--------------------+
 |                    |
 v                    v
PAYMENT              TICKET
                       |
                       | 1 : 0..1
                       v
                ATTENDANCE_RECORD


USER
 |
 +---- Creates Bookings
 |
 +---- Performs Check-ins
 |
 +---- Performs Administrative Actions

EVENT
 |
 +---- Reviewed by Administrator
````

### **Relationship Rules**

* A user can have zero or one organizer profile.  
* An organizer profile belongs to one user.  
* An organizer can create multiple events.  
* An event can have multiple ticket categories.  
* A ticket category can be referenced by multiple bookings.  
* A user can create multiple bookings.  
* A booking belongs to one attendee and one ticket category.  
* A booking can have one or more payment attempts.  
* A confirmed booking can generate multiple individual tickets.  
* Each ticket can have at most one attendance record.  
* An attendance record identifies the organizer or authorized user who performed the check-in.  
* Activity logs can reference the user responsible for an action.

# **2\. Complete Database Schema**

All names below represent logical Django model and database fields. Django may generate physical table names using the application label.

## **2.1 USERS**

**Purpose:** Store user account information and authentication details.

**Django Model:** Custom User extending `AbstractUser`.

| Column | Data Type | Constraints | Description |
| ----- | ----- | ----- | ----- |
| id | BIGINT | PK, Auto Increment | Unique user identifier |
| username | VARCHAR(150) | Unique, Nullable if email login is used | Username |
| email | VARCHAR(254) | Unique, Not Null | User email |
| password | VARCHAR(128) | Not Null | Django password hash |
| first\_name | VARCHAR(150) | Optional | First name |
| last\_name | VARCHAR(150) | Optional | Last name |
| role | VARCHAR(20) | Not Null | ATTENDEE, ORGANIZER, ADMIN |
| is\_active | BOOLEAN | Default TRUE | Account activation |
| is\_staff | BOOLEAN | Default FALSE | Django admin access |
| is\_superuser | BOOLEAN | Default FALSE | Superuser permission |
| date\_joined | TIMESTAMPTZ | Not Null | Registration timestamp |
| last\_login | TIMESTAMPTZ | Nullable | Last login timestamp |

### **Rules**

* Email must be unique.  
* Passwords must be handled by Django's authentication system.  
* Never store plaintext passwords.  
* The role field determines application-level access.  
* Django's `is_staff` and `is_superuser` fields must not be treated as substitutes for application role checks.  
* Administrative accounts must be created through an authorized process.

### **Indexes**

* UNIQUE INDEX on `email`.  
* INDEX on `role`.  
* INDEX on `is_active`.

## **2.2 ORGANIZER\_PROFILES**

**Purpose:** Store additional information for users who manage events.

| Column | Data Type | Constraints | Description |
| ----- | ----- | ----- | ----- |
| id | BIGINT | PK, Auto Increment | Organizer profile ID |
| user\_id | BIGINT | FK → users.id, UNIQUE, Not Null | Owner account |
| organization\_name | VARCHAR(255) | Not Null | Organization name |
| description | TEXT | Nullable | Organization description |
| contact\_email | VARCHAR(254) | Not Null | Contact email |
| created\_at | TIMESTAMPTZ | Not Null | Profile creation |
| updated\_at | TIMESTAMPTZ | Not Null | Last update |

### **Relationships**

* One user can have one organizer profile.  
* An organizer profile belongs to exactly one user.  
* An organizer profile is required for event creation.

### **Rules**

* Only users with the ORGANIZER role can own an organizer profile.  
* Users cannot modify another organizer's profile.  
* An organizer must have a valid profile before creating an event.

### **Indexes**

* UNIQUE INDEX on `user_id`.  
* INDEX on `organization_name`.

## **2.3 EVENTS**

**Purpose:** Store event information created by organizers.

| Column | Data Type | Constraints | Description |
| ----- | ----- | ----- | ----- |
| id | BIGINT | PK, Auto Increment | Event ID |
| organizer\_id | BIGINT | FK → organizer\_profiles.id, Not Null | Event owner |
| title | VARCHAR(255) | Not Null | Event title |
| slug | VARCHAR(280) | Unique | URL-friendly event identifier |
| description | TEXT | Not Null | Event description |
| category | VARCHAR(50) | Not Null | Event category |
| banner\_image | VARCHAR(500) | Nullable | Uploaded banner path |
| venue | VARCHAR(255) | Not Null | Venue name |
| venue\_address | TEXT | Nullable | Venue address |
| city | VARCHAR(100) | Nullable | Event city |
| start\_time | TIMESTAMPTZ | Not Null | Event start |
| end\_time | TIMESTAMPTZ | Not Null | Event end |
| capacity | INTEGER | Not Null | Maximum event capacity |
| status | VARCHAR(30) | Not Null | Event publication state |
| reviewed\_by\_id | BIGINT | FK → users.id, Nullable | Reviewing administrator |
| reviewed\_at | TIMESTAMPTZ | Nullable | Review timestamp |
| rejection\_reason | TEXT | Nullable | Reason for rejection |
| created\_at | TIMESTAMPTZ | Not Null | Creation timestamp |
| updated\_at | TIMESTAMPTZ | Not Null | Last update |

### **Event Categories**

Suggested values:

* TECHNICAL  
* CULTURAL  
* SPORTS  
* WORKSHOP  
* SEMINAR  
* COMPETITION  
* OTHER

Categories may be implemented using Django TextChoices.

### **Event Statuses**

* DRAFT  
* PENDING\_REVIEW  
* PUBLISHED  
* REJECTED  
* CANCELLED  
* COMPLETED

### **Rules**

* Every event must belong to one organizer.  
* Organizers can manage only their own events.  
* Only PUBLISHED events are visible in public event discovery.  
* An event must have a valid start and end time.  
* End time must be later than start time.  
* Capacity must be a positive integer.  
* Published events should not be silently modified in ways that invalidate existing bookings.  
* Rejected events must include a rejection reason.  
* Only authorized administrators can approve or reject events.

### **Indexes**

* INDEX on `organizer_id`.  
* INDEX on `status`.  
* INDEX on `category`.  
* INDEX on `start_time`.  
* INDEX on `(status, start_time)`.  
* UNIQUE INDEX on `slug`.

## **2.4 TICKET\_TYPES**

**Purpose:** Store ticket categories and their inventory for each event.

| Column | Data Type | Constraints | Description |
| ----- | ----- | ----- | ----- |
| id | BIGINT | PK, Auto Increment | Ticket type ID |
| event\_id | BIGINT | FK → events.id, Not Null | Associated event |
| name | VARCHAR(100) | Not Null | Ticket category |
| description | TEXT | Nullable | Ticket description |
| price | NUMERIC(10,2) | Not Null, \>= 0 | Ticket price |
| quantity\_available | INTEGER | Not Null, \>= 0 | Total ticket inventory |
| sales\_start | TIMESTAMPTZ | Nullable | Sales start time |
| sales\_end | TIMESTAMPTZ | Nullable | Sales end time |
| is\_active | BOOLEAN | Default TRUE | Ticket availability |
| created\_at | TIMESTAMPTZ | Not Null | Creation timestamp |
| updated\_at | TIMESTAMPTZ | Not Null | Last update |

### **Example Ticket Categories**

* Early Bird  
* General  
* VIP

### **Rules**

* Every ticket category belongs to one event.  
* Ticket prices cannot be negative.  
* Ticket inventory cannot be negative.  
* Organizers can manage ticket categories only for their own events.  
* Ticket quantity cannot be reduced below the number of confirmed and actively reserved tickets.  
* A ticket category cannot be deleted if existing bookings or tickets depend on it. Deactivation should be used instead.  
* Currency should be consistently configured for the application. For the initial India-focused deployment, INR may be used.

### **Inventory Calculation**

The system must distinguish:

* Total quantity.  
* Confirmed/sold quantity.  
* Actively reserved quantity.  
* Available quantity.

For a ticket category:

`Available = Total Quantity - Confirmed Quantity - Active Reserved Quantity`

The database must use transaction-protected operations to keep inventory consistent.

### **Indexes**

* INDEX on `event_id`.  
* INDEX on `(event_id, is_active)`.  
* INDEX on `sales_start`.  
* INDEX on `sales_end`.

## **2.4.1 INVENTORY_RESERVATIONS**

**Purpose:** Track temporary ticket quantity holds independently from durable booking and payment history.

| Column | Data Type | Constraints | Description |
| ----- | ----- | ----- | ----- |
| id | BIGINT | PK, Auto Increment | Reservation ID |
| booking_id | BIGINT | FK → bookings.id, UNIQUE, Not Null | Booking held |
| ticket_category_id | BIGINT | FK → ticket_types.id, Not Null | Reserved inventory |
| quantity | INTEGER | Not Null, > 0 | Quantity held |
| expires_at | TIMESTAMPTZ | Not Null, Indexed | Hold expiry |
| released_at | TIMESTAMPTZ | Nullable | Explicit release time |
| created_at | TIMESTAMPTZ | Not Null | Hold creation |

Expired or released reservations do not count against availability. Reservation and booking status updates must be performed transactionally; booking history is retained after release.

## **2.5 BOOKINGS**

**Purpose:** Store attendee booking and registration information.

A booking represents a reservation for a specific ticket category and quantity.

| Column | Data Type | Constraints | Description |
| ----- | ----- | ----- | ----- |
| id | BIGINT | PK, Auto Increment | Booking ID |
| booking\_reference | UUID | Unique, Not Null | Public booking reference |
| attendee\_id | BIGINT | FK → users.id, Not Null | Attendee |
| event\_id | BIGINT | FK → events.id, Not Null | Associated event |
| ticket\_type\_id | BIGINT | FK → ticket\_types.id, Not Null | Selected ticket category |
| quantity | INTEGER | Not Null, \> 0 | Number of tickets |
| unit\_price | NUMERIC(10,2) | Not Null, \>= 0 | Price per ticket at booking |
| total\_amount | NUMERIC(10,2) | Not Null, \>= 0 | Booking total |
| status | VARCHAR(30) | Not Null | Booking state |
| hold\_expires\_at | TIMESTAMPTZ | Nullable | Reservation expiry |
| confirmed\_at | TIMESTAMPTZ | Nullable | Confirmation time |
| created\_at | TIMESTAMPTZ | Not Null | Booking creation |
| updated\_at | TIMESTAMPTZ | Not Null | Last update |

### **Booking Statuses**

* PENDING\_PAYMENT  
* CONFIRMED  
* FAILED  
* EXPIRED  
* CANCELLED

### **Rules**

* Every booking belongs to one attendee.  
* Every booking references one event and one ticket category.  
* The selected ticket category must belong to the selected event.  
* Quantity must be greater than zero.  
* Unit price and total amount must be stored as booking-time snapshots.  
* A confirmed booking must have a valid payment outcome or be a valid free registration.  
* Free bookings can be confirmed without a Stripe payment.  
* Paid bookings must not be confirmed until payment is verified.  
* Expired reservations must release their inventory.  
* Booking references must be unique and difficult to guess.

### **Booking Amount**

`total_amount = unit_price × quantity`

The backend must calculate the amount. Never trust a total amount supplied by the browser.

### **Indexes**

* UNIQUE INDEX on `booking_reference`.  
* INDEX on `attendee_id`.  
* INDEX on `event_id`.  
* INDEX on `ticket_type_id`.  
* INDEX on `status`.  
* INDEX on `hold_expires_at`.  
* INDEX on `(attendee_id, created_at)`.

## **2.6 PAYMENTS**

**Purpose:** Store payment attempts and transaction references.

A booking may have multiple payment attempts, but only one successful payment should satisfy the booking.

| Column | Data Type | Constraints | Description |
| ----- | ----- | ----- | ----- |
| id | BIGINT | PK, Auto Increment | Payment ID |
| booking\_id | BIGINT | FK → bookings.id, Not Null | Associated booking |
| provider | VARCHAR(30) | Not Null | STRIPE |
| stripe\_checkout\_session\_id | VARCHAR(255) | Unique, Nullable | Stripe Checkout Session |
| stripe\_payment\_intent\_id | VARCHAR(255) | Unique, Nullable | Stripe Payment Intent |
| amount | NUMERIC(10,2) | Not Null | Payment amount |
| currency | VARCHAR(3) | Not Null | Currency code |
| status | VARCHAR(30) | Not Null | Payment status |
| failure\_reason | TEXT | Nullable | Payment failure information |
| paid\_at | TIMESTAMPTZ | Nullable | Successful payment time |
| created\_at | TIMESTAMPTZ | Not Null | Payment creation |
| updated\_at | TIMESTAMPTZ | Not Null | Last update |

### **Payment Statuses**

* PENDING  
* PROCESSING  
* SUCCEEDED  
* FAILED

### **Rules**

* Every payment belongs to one booking.  
* Payment amount must match the booking amount.  
* Only Stripe Test Mode is used in V1.  
* A successful payment must be verified server-side.  
* Payment identifiers must be unique when present.  
* A booking cannot be confirmed twice through multiple payment attempts.  
* Do not store card numbers, CVV values, or sensitive payment credentials.

### **Indexes**

* INDEX on `booking_id`.  
* UNIQUE INDEX on `stripe_checkout_session_id`.  
* UNIQUE INDEX on `stripe_payment_intent_id`.  
* INDEX on `status`.  
* INDEX on `created_at`.

## **2.7 PAYMENT\_WEBHOOK\_EVENTS**

**Purpose:** Track processed Stripe webhook events and prevent duplicate processing.

| Column | Data Type | Constraints | Description |
| ----- | ----- | ----- | ----- |
| id | BIGINT | PK, Auto Increment | Record ID |
| stripe\_event\_id | VARCHAR(255) | Unique, Not Null | Stripe event identifier |
| event\_type | VARCHAR(150) | Not Null | Stripe event type |
| processing\_status | VARCHAR(20) | Not Null | Processing result |
| processed\_at | TIMESTAMPTZ | Nullable | Processing timestamp |
| created\_at | TIMESTAMPTZ | Not Null | Receipt timestamp |

### **Processing Statuses**

* RECEIVED  
* PROCESSED  
* FAILED

### **Rules**

* Stripe event identifiers must be unique.  
* Duplicate webhook events must not cause duplicate payments or tickets.  
* Verify the webhook signature before processing.  
* Failed processing should be logged and safely retryable.  
* Do not store unnecessary sensitive webhook payload information.

### **Indexes**

* UNIQUE INDEX on `stripe_event_id`.  
* INDEX on `processing_status`.  
* INDEX on `created_at`.

## **2.8 TICKETS**

**Purpose:** Store individual digital tickets generated from confirmed bookings.

A booking for three tickets must generate three individual ticket records.

| Column | Data Type | Constraints | Description |
| ----- | ----- | ----- | ----- |
| id | BIGINT | PK, Auto Increment | Ticket ID |
| ticket\_reference | UUID | Unique, Not Null | Unique ticket identifier |
| booking\_id | BIGINT | FK → bookings.id, Not Null | Parent booking |
| status | VARCHAR(20) | Not Null | Ticket status |
| qr\_image | VARCHAR(500) | Nullable | QR image storage path |
| issued\_at | TIMESTAMPTZ | Not Null | Ticket generation time |
| used\_at | TIMESTAMPTZ | Nullable | Check-in time |
| created\_at | TIMESTAMPTZ | Not Null | Creation timestamp |

### **Ticket Statuses**

* ACTIVE  
* USED  
* VOID

### **Rules**

* Every ticket belongs to one booking.  
* Tickets are generated only after booking confirmation.  
* Every ticket must have a unique reference.  
* QR codes must contain a verifiable ticket reference or secure token.  
* Sensitive attendee information must not be embedded in the QR code.  
* A ticket can be checked in only once.  
* A used ticket cannot return to ACTIVE through normal attendee operations.  
* A cancelled or invalidated booking must not allow ticket entry.

### **Ticket Quantity Rule**

If a booking quantity is 3, exactly 3 ticket records should be generated.

Ticket creation must be idempotent so that duplicate payment webhooks do not generate additional tickets.

### **Indexes**

* UNIQUE INDEX on `ticket_reference`.  
* INDEX on `booking_id`.  
* INDEX on `status`.

## **2.9 ATTENDANCE\_RECORDS**

**Purpose:** Record successful event check-ins.

| Column | Data Type | Constraints | Description |
| ----- | ----- | ----- | ----- |
| id | BIGINT | PK, Auto Increment | Attendance ID |
| ticket\_id | BIGINT | FK → tickets.id, UNIQUE, Not Null | Verified ticket |
| event\_id | BIGINT | FK → events.id, Not Null | Event attended |
| checked\_in\_by\_id | BIGINT | FK → users.id, Not Null | Authorized organizer/user |
| checked\_in\_at | TIMESTAMPTZ | Not Null | Check-in time |
| method | VARCHAR(20) | Not Null | QR or MANUAL |

### **Check-in Methods**

* QR  
* MANUAL

### **Rules**

* Every attendance record belongs to one ticket.  
* A ticket can have at most one successful attendance record.  
* The event must match the ticket's booking event.  
* The booking must be confirmed.  
* The ticket must be ACTIVE before check-in.  
* Only authorized organizers can check in tickets for their own events.  
* A second attempt must return an ALREADY\_USED result.  
* Ticket status update and attendance creation must occur in one transaction.

### **Indexes**

* UNIQUE INDEX on `ticket_id`.  
* INDEX on `event_id`.  
* INDEX on `checked_in_by_id`.  
* INDEX on `checked_in_at`.  
* INDEX on `(event_id, checked_in_at)`.

## **2.10 ACTIVITY\_LOGS**

**Purpose:** Maintain records of important administrative and platform actions.

| Column | Data Type | Constraints | Description |
| ----- | ----- | ----- | ----- |
| id | BIGINT | PK, Auto Increment | Log ID |
| user\_id | BIGINT | FK → users.id, Nullable | Actor |
| action | VARCHAR(100) | Not Null | Action performed |
| entity\_type | VARCHAR(100) | Nullable | Related entity type |
| entity\_id | VARCHAR(100) | Nullable | Related entity identifier |
| description | TEXT | Nullable | Action details |
| ip\_address | INET | Nullable | Request IP |
| created\_at | TIMESTAMPTZ | Not Null | Action timestamp |

### **Example Actions**

* USER\_REGISTERED  
* EVENT\_CREATED  
* EVENT\_UPDATED  
* EVENT\_APPROVED  
* EVENT\_REJECTED  
* BOOKING\_CONFIRMED  
* PAYMENT\_FAILED  
* TICKET\_CHECKED\_IN

### **Rules**

* Important administrative actions should be recorded.  
* Activity logs should not store passwords, secret keys, or sensitive payment information.  
* Regular users must not modify or delete audit records.  
* Deletion of a user should not silently erase important administrative history; use an appropriate retention policy.

### **Indexes**

* INDEX on `user_id`.  
* INDEX on `action`.  
* INDEX on `(entity_type, entity_id)`.  
* INDEX on `created_at`.

# **3\. Enums & Status Definitions**

Django TextChoices or equivalent application-level enumerations should be used for controlled status values.

The database should also enforce appropriate constraints where practical.

## **3.1 User Roles**

| Value | Description |
| ----- | ----- |
| ATTENDEE | User who discovers and books events |
| ORGANIZER | User who creates and manages events |
| ADMIN | Platform administrator |

## **3.2 Event Status**

| Value | Description |
| ----- | ----- |
| DRAFT | Event is being prepared |
| PENDING\_REVIEW | Submitted for administrator review |
| PUBLISHED | Approved and visible publicly |
| REJECTED | Rejected by administrator |
| CANCELLED | Event cancelled |
| COMPLETED | Event has finished |

## **3.3 Booking Status**

| Value | Description |
| ----- | ----- |
| PENDING\_PAYMENT | Booking created and awaiting payment |
| CONFIRMED | Booking successfully completed |
| FAILED | Booking attempt failed |
| EXPIRED | Temporary reservation expired |
| CANCELLED | Booking cancelled where supported |

### **Valid Transitions**

```
PENDING_PAYMENT
      |
      +----> CONFIRMED
      |
      +----> FAILED
      |
      +----> EXPIRED
      |
      +----> CANCELLED
```

A failed, expired, or cancelled booking must not be confirmed through an ordinary client request.

Late payment events require a separate reconciliation process.

## **3.4 Payment Status**

| Value | Description |
| ----- | ----- |
| PENDING | Payment record created |
| PROCESSING | Payment processing in progress |
| SUCCEEDED | Payment verified successfully |
| FAILED | Payment unsuccessful |

## **3.5 Ticket Status**

| Value | Description |
| ----- | ----- |
| ACTIVE | Valid and unused ticket |
| USED | Successfully checked in |
| VOID | Invalidated ticket |

### **Valid Transitions**

```
ACTIVE
  |
  +----> USED
  |
  +----> VOID
```

## **3.6 Attendance Status**

Attendance is represented by the existence of an attendance record.

| Result | Description |
| ----- | ----- |
| CHECKED\_IN | Attendance successfully recorded |
| ALREADY\_USED | Ticket already has an attendance record |
| INVALID | Ticket does not exist or is not valid |
| WRONG\_EVENT | Ticket belongs to another event |
| UNCONFIRMED | Booking is not confirmed |

These are verification response states, not separate persistent attendance statuses.

## **3.7 Ticket Inventory States**

Inventory is derived from total ticket quantity, confirmed bookings, and active reservations.

| State | Description |
| ----- | ----- |
| AVAILABLE | Tickets remain available |
| LOW\_AVAILABILITY | Remaining inventory is low |
| SOLD\_OUT | No tickets available |
| INACTIVE | Ticket category is disabled |

LOW\_AVAILABILITY is a display condition, not a required database status.

## **3.8 Seat States**

Seat-level reservation is not included in Eventra V1.

Therefore, the following are NOT applicable:

* AVAILABLE\_SEAT  
* LOCKED\_SEAT  
* RESERVED\_SEAT  
* BOOKED\_SEAT

Do not create a seats table or seat-locking functionality.

## **3.9 Match States**

Match or matchmaking functionality is not part of Eventra.

No match-state enum or match table should be created.

## **3.10 Companion States**

Companion matching, attendee pairing, and companion management are not part of Eventra V1.

No companion-state enum or companion table should be created.

# **4\. Access Control & Security Rules**

## **4.1 General Authorization Strategy**

Eventra will use Django authentication, role-based authorization, and backend ownership checks.

PostgreSQL foreign keys and constraints enforce relational integrity.

Django ORM authorization checks are the primary application-level access-control mechanism.

PostgreSQL Row-Level Security (RLS) is not required for the initial V1 implementation.

Do not assume that hiding frontend controls provides security.

Every protected operation must verify permissions on the backend.

## **4.2 Table-Level Access Rules**

| Table | Attendee | Organizer | Administrator |
| ----- | ----- | ----- | ----- |
| users | Own profile | Own profile | Manage users |
| organizer\_profiles | No access to private data | Own profile | View/manage |
| events | Published events | Own events | All events |
| ticket\_types | Active public ticket options | Own event ticket types | All |
| bookings | Own bookings | Own event bookings, as authorized | Platform oversight |
| payments | Own payment information | Limited event payment summaries | Authorized oversight |
| payment\_webhook\_events | No access | No access | Restricted internal access |
| tickets | Own tickets | Verification information for own events | Authorized oversight |
| attendance\_records | No access to other attendees' records | Own event attendance | Platform oversight |
| activity\_logs | No access | No access to platform-wide logs | Authorized administrators |

## **4.3 User Authorization Rules**

* Users can update their own permitted profile fields.  
* Users cannot change their own role.  
* Only authorized administrators can assign or change roles.  
* Passwords must be managed through Django authentication.  
* Users cannot access another user's private account information.

## **4.4 Organizer Authorization Rules**

* Organizers can access only their own organizer profile.  
* Organizers can create events under their own profile.  
* Organizers can modify only events they own.  
* Organizers can modify ticket categories belonging to their own events.  
* Organizers can view bookings and attendees only for events they manage.  
* Organizers cannot access platform-wide user management.  
* Organizers cannot approve or reject their own events.

## **4.5 Event Authorization Rules**

* Public users can view only published events.  
* Organizers can view and manage their own draft and submitted events.  
* Administrators can view all events.  
* Only authorized administrators can approve or reject events.  
* Organizers cannot change `reviewed_by_id` or administrator review fields.  
* Event ownership must be checked for every update and deletion.

## **4.6 Booking Authorization Rules**

* Attendees can create bookings for themselves.  
* Attendees can view only their own bookings.  
* Attendees cannot modify booking totals or payment status directly.  
* Organizers can view booking information for their own events.  
* Organizers cannot change payment confirmation.  
* Administrators can access booking information for legitimate administrative purposes.  
* Booking creation must validate ticket ownership and availability.

## **4.7 Payment Authorization Rules**

* Attendees can view their own payment status and relevant transaction information.  
* Organizers may view authorized event-level sales summaries.  
* Organizers cannot modify payment records.  
* Payment status changes must originate from trusted backend processing.  
* Webhook processing must verify Stripe signatures.  
* Payment secrets must never be exposed to users.  
* Payment records must not expose sensitive payment information.

## **4.8 Ticket Authorization Rules**

* Attendees can access their own confirmed tickets.  
* Organizers can verify tickets belonging to their own events.  
* Ticket references must not be sufficient to bypass backend verification.  
* A ticket cannot be checked in twice.  
* Ticket state changes must be performed by authorized backend operations.  
* Ticket QR codes must not expose private attendee information.

## **4.9 Attendance Authorization Rules**

* Organizers can record attendance for their own events.  
* Only authorized users can perform check-ins.  
* A ticket must belong to the event being checked in.  
* Each ticket can have only one attendance record.  
* Attendees cannot create or modify attendance records.  
* Attendance history must not be editable through ordinary organizer or attendee forms.

## **4.10 Administrator Authorization Rules**

Only authorized administrators can:

* View platform-wide user information.  
* Manage user roles.  
* Review events.  
* Approve or reject events.  
* View administrative activity logs.

Administrative actions should be recorded in activity\_logs.

## **4.11 PostgreSQL Row-Level Security**

RLS is optional and is not part of the initial implementation requirement.

If RLS is introduced in a future version:

* Define policies for each protected table.  
* Set user identity context securely for every database transaction.  
* Ensure application connections cannot bypass the policies.  
* Test policies independently of frontend restrictions.  
* Never rely on client-supplied user IDs for authorization.

For V1, Django permissions, ownership checks, and PostgreSQL constraints are sufficient for the planned deployment.

# **5\. Core API Endpoints / Server Actions**

## **5.1 API Architecture**

Eventra uses Django views and Django templates.

The following endpoints describe the logical server-side operations needed by the frontend.

They can return JSON for asynchronous interactions or render HTML pages for normal browser navigation.

A separate Django REST Framework installation is not assumed.

### **Base URL**

```
/
```

### **API Prefix**

```
/api/
```

### **General Response Format**

Successful response:

```
{
  "success": true,
  "message": "Operation completed successfully.",
  "data": {}
}
```

Error response:

```
{
  "success": false,
  "message": "Unable to complete the request.",
  "errors": {}
}
```

### **HTTP Status Codes**

| Status | Meaning |
| ----- | ----- |
| 200 | Successful request |
| 201 | Resource created |
| 204 | Successful request without response body |
| 400 | Invalid request |
| 401 | Authentication required |
| 403 | Permission denied |
| 404 | Resource not found |
| 409 | Conflict, unavailable inventory, or duplicate operation |
| 422 | Semantically invalid input, if used consistently |
| 500 | Internal server error |

Django's default CSRF protection must remain enabled for session-authenticated state-changing requests.

# **6\. Authentication Endpoints**

## **6.1 Register**

**Method:** POST  
**Route:** `/api/auth/register/`  
**Access:** Public

### **Request**

```
{
  "first_name": "John",
  "last_name": "Doe",
  "email": "john@example.com",
  "password": "StrongPassword123",
  "role": "ATTENDEE"
}
```

### **Rules**

* Email must be unique.  
* Password must satisfy configured password validators.  
* Public registration must not allow ADMIN role assignment.  
* Organizer registration may create an organizer profile through a separate validated flow.

### **Success Response**

**Status:** 201

```
{
  "success": true,
  "message": "Account created successfully.",
  "data": {
    "user_id": 12,
    "email": "john@example.com",
    "role": "ATTENDEE"
  }
}
```

## **6.2 Login**

**Method:** POST  
**Route:** `/api/auth/login/`  
**Access:** Public

### **Request**

```
{
  "email": "john@example.com",
  "password": "StrongPassword123"
}
```

### **Success Response**

```
{
  "success": true,
  "message": "Login successful.",
  "data": {
    "user_id": 12,
    "role": "ATTENDEE",
    "redirect_url": "/"
  }
}
```

Django must establish the authenticated session using its session framework.

## **6.3 Logout**

**Method:** POST  
**Route:** `/api/auth/logout/`  
**Access:** Authenticated

### **Success Response**

```
{
  "success": true,
  "message": "Logged out successfully."
}
```

## **6.4 Current User**

**Method:** GET  
**Route:** `/api/auth/me/`  
**Access:** Authenticated

### **Response**

```
{
  "success": true,
  "data": {
    "id": 12,
    "email": "john@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": "ATTENDEE"
  }
}
```

# **7\. Event Discovery & Management Endpoints**

## **7.1 List Published Events**

**Method:** GET  
**Route:** `/api/events/`  
**Access:** Public

### **Query Parameters**

```
?search=music
&category=CULTURAL
&ordering=start_time
&page=1
```

### **Response**

```
{
  "success": true,
  "data": {
    "events": [
      {
        "id": 101,
        "title": "Music Festival",
        "category": "CULTURAL",
        "venue": "Main Auditorium",
        "start_time": "2026-12-20T10:00:00+05:30",
        "banner_image": "/media/event_banners/music.jpg",
        "status": "PUBLISHED"
      }
    ],
    "page": 1
  }
}
```

Only published events should be returned to public users.

## **7.2 Event Details**

**Method:** GET  
**Route:** `/api/events/{event_id}/`  
**Access:** Public for published events

### **Response**

```
{
  "success": true,
  "data": {
    "id": 101,
    "title": "Music Festival",
    "description": "A live music event.",
    "category": "CULTURAL",
    "venue": "Main Auditorium",
    "venue_address": "Campus Road",
    "start_time": "2026-12-20T10:00:00+05:30",
    "end_time": "2026-12-20T18:00:00+05:30",
    "capacity": 500,
    "organizer": {
      "organization_name": "Cultural Club"
    },
    "ticket_types": [
      {
        "id": 1,
        "name": "General",
        "price": "100.00",
        "available": 150
      }
    ]
  }
}
```

## **7.3 Create Event**

**Method:** POST  
**Route:** `/api/organizer/events/`  
**Access:** Organizer

### **Request**

```
{
  "title": "Tech Conference",
  "description": "A technical conference.",
  "category": "TECHNICAL",
  "venue": "College Auditorium",
  "venue_address": "College Campus",
  "start_time": "2026-12-20T10:00:00+05:30",
  "end_time": "2026-12-20T17:00:00+05:30",
  "capacity": 300
}
```

### **Response**

```
{
  "success": true,
  "message": "Event created successfully.",
  "data": {
    "event_id": 102,
    "status": "DRAFT"
  }
}
```

## **7.4 Update Event**

**Method:** PATCH  
**Route:** `/api/organizer/events/{event_id}/`  
**Access:** Event owner

### **Request**

```
{
  "title": "Updated Tech Conference",
  "capacity": 350
}
```

### **Rules**

* Only the owner can update the event.  
* Protected administrator review fields cannot be modified by the organizer.  
* Changes must not invalidate existing bookings.

## **7.5 Submit Event for Review**

**Method:** POST  
**Route:** `/api/organizer/events/{event_id}/submit/`  
**Access:** Event owner

### **Response**

```
{
  "success": true,
  "message": "Event submitted for review.",
  "data": {
    "event_id": 102,
    "status": "PENDING_REVIEW"
  }
}
```

## **7.6 Approve or Reject Event**

**Method:** POST  
**Route:** `/api/admin/events/{event_id}/review/`  
**Access:** Administrator

### **Request**

```
{
  "decision": "APPROVE",
  "rejection_reason": null
}
```

For rejection:

```
{
  "decision": "REJECT",
  "rejection_reason": "Incomplete event information."
}
```

### **Response**

```
{
  "success": true,
  "message": "Event review completed.",
  "data": {
    "event_id": 102,
    "status": "PUBLISHED"
  }
}
```

# **8\. Ticket Management Endpoints**

## **8.1 Create Ticket Category**

**Method:** POST  
**Route:** `/api/organizer/events/{event_id}/ticket-types/`  
**Access:** Event owner

### **Request**

```
{
  "name": "General",
  "description": "Standard entry ticket.",
  "price": "100.00",
  "quantity_available": 200
}
```

### **Response**

```
{
  "success": true,
  "message": "Ticket category created.",
  "data": {
    "ticket_type_id": 1,
    "name": "General",
    "price": "100.00",
    "quantity_available": 200
  }
}
```

## **8.2 Update Ticket Category**

**Method:** PATCH  
**Route:** `/api/organizer/ticket-types/{ticket_type_id}/`  
**Access:** Event owner

### **Request**

```
{
  "price": "150.00",
  "is_active": true
}
```

### **Rules**

* Validate the ticket category belongs to the organizer's event.  
* Do not reduce inventory below confirmed and actively reserved quantities.  
* Existing booking prices must remain unchanged.

## **8.3 View Ticket Availability**

**Method:** GET  
**Route:** `/api/ticket-types/{ticket_type_id}/availability/`  
**Access:** Public for published events

### **Response**

```
{
  "success": true,
  "data": {
    "ticket_type_id": 1,
    "total_quantity": 200,
    "available_quantity": 150,
    "is_available": true
  }
}
```

Availability displayed to users is informational. The booking operation must recheck inventory inside a transaction.

# **9\. Booking & Registration Endpoints**

## **9.1 Create Booking**

**Method:** POST  
**Route:** `/api/bookings/`  
**Access:** Authenticated attendee

### **Request**

```
{
  "event_id": 101,
  "ticket_type_id": 1,
  "quantity": 2
}
```

### **Backend Responsibilities**

1. Verify attendee authentication.  
2. Verify the event is published and eligible for booking.  
3. Verify the ticket category belongs to the event.  
4. Validate ticket sales dates.  
5. Lock the ticket inventory row.  
6. Calculate the booking amount on the backend.  
7. Check available inventory.  
8. Create a booking.  
9. Reserve inventory for paid bookings.  
10. Confirm valid free bookings immediately.  
11. Return the booking result.

### **Free Booking Response**

```
{
  "success": true,
  "message": "Booking confirmed.",
  "data": {
    "booking_reference": "b2e1d7a0-1234-4567-8901-123456789012",
    "status": "CONFIRMED",
    "quantity": 2,
    "total_amount": "0.00",
    "ticket_url": "/my-tickets/"
  }
}
```

### **Paid Booking Response**

```
{
  "success": true,
  "message": "Booking created. Complete payment to confirm.",
  "data": {
    "booking_reference": "b2e1d7a0-1234-4567-8901-123456789012",
    "status": "PENDING_PAYMENT",
    "quantity": 2,
    "total_amount": "200.00",
    "payment_required": true
  }
}
```

### **Error Response**

If inventory is insufficient:

**Status:** 409

```
{
  "success": false,
  "message": "Not enough tickets available."
}
```

## **9.2 View My Bookings**

**Method:** GET  
**Route:** `/api/bookings/my/`  
**Access:** Authenticated attendee

### **Response**

```
{
  "success": true,
  "data": {
    "bookings": [
      {
        "booking_reference": "b2e1d7a0-1234-4567-8901-123456789012",
        "event_title": "Music Festival",
        "ticket_type": "General",
        "quantity": 2,
        "total_amount": "200.00",
        "status": "CONFIRMED"
      }
    ]
  }
}
```

## **9.3 Booking Details**

**Method:** GET  
**Route:** `/api/bookings/{booking_reference}/`  
**Access:** Booking owner or authorized administrator

### **Response**

```
{
  "success": true,
  "data": {
    "booking_reference": "b2e1d7a0-1234-4567-8901-123456789012",
    "event_title": "Music Festival",
    "ticket_type": "General",
    "quantity": 2,
    "total_amount": "200.00",
    "status": "CONFIRMED"
  }
}
```

# **10\. Payment Endpoints**

## **10.1 Create Stripe Checkout Session**

**Method:** POST  
**Route:** `/api/payments/create-checkout-session/`  
**Access:** Booking owner

### **Request**

```
{
  "booking_reference": "b2e1d7a0-1234-4567-8901-123456789012"
}
```

### **Backend Responsibilities**

* Verify booking ownership.  
* Verify booking is pending payment.  
* Verify reservation has not expired.  
* Retrieve the amount from the database.  
* Create a Stripe Checkout Session.  
* Store the Stripe session identifier.  
* Return the checkout URL.

### **Response**

```
{
  "success": true,
  "message": "Checkout session created.",
  "data": {
    "checkout_url": "https://checkout.stripe.com/...",
    "booking_reference": "b2e1d7a0-1234-4567-8901-123456789012"
  }
}
```

The checkout URL must come from Stripe's API response. It must never be constructed manually.

## **10.2 Stripe Webhook**

**Method:** POST  
**Route:** `/api/payments/stripe/webhook/`  
**Access:** Stripe webhook signature verification

### **Responsibilities**

* Verify Stripe signature.  
* Identify the webhook event.  
* Check whether the event was already processed.  
* Locate the associated payment and booking.  
* Verify payment details.  
* Update payment status.  
* Confirm an eligible booking.  
* Generate the correct number of tickets.  
* Release or reconcile inventory when necessary.

### **Response**

```
{
  "success": true,
  "message": "Webhook received."
}
```

The webhook must return an appropriate HTTP response to Stripe and must not depend on a logged-in user session.

## **10.3 Payment Status**

**Method:** GET  
**Route:** `/api/payments/status/{booking_reference}/`  
**Access:** Booking owner

### **Response**

```
{
  "success": true,
  "data": {
    "booking_reference": "b2e1d7a0-1234-4567-8901-123456789012",
    "booking_status": "CONFIRMED",
    "payment_status": "SUCCEEDED"
  }
}
```

The endpoint must return database-backed verified status, not a status supplied by the browser.

# **11\. Digital Ticket & QR Endpoints**

## **11.1 View My Tickets**

**Method:** GET  
**Route:** `/api/tickets/my/`  
**Access:** Authenticated attendee

### **Response**

```
{
  "success": true,
  "data": {
    "tickets": [
      {
        "ticket_reference": "e8a1d7a0-1234-4567-8901-123456789012",
        "event_title": "Music Festival",
        "ticket_type": "General",
        "status": "ACTIVE",
        "qr_image": "/media/qr_codes/ticket_123.png"
      }
    ]
  }
}
```

## **11.2 Ticket Details**

**Method:** GET  
**Route:** `/api/tickets/{ticket_reference}/`  
**Access:** Ticket owner or authorized organizer

### **Response**

```
{
  "success": true,
  "data": {
    "ticket_reference": "e8a1d7a0-1234-4567-8901-123456789012",
    "event_title": "Music Festival",
    "venue": "Main Auditorium",
    "ticket_type": "General",
    "status": "ACTIVE",
    "qr_image": "/media/qr_codes/ticket_123.png"
  }
}
```

# **12\. QR Verification & Attendance Endpoints**

## **12.1 Verify QR Ticket**

**Method:** POST  
**Route:** `/api/attendance/verify/`  
**Access:** Authorized organizer

### **Request**

```
{
  "ticket_reference": "e8a1d7a0-1234-4567-8901-123456789012",
  "event_id": 101
}
```

### **Backend Responsibilities**

1. Verify organizer access to the event.  
2. Retrieve the ticket.  
3. Lock the ticket row.  
4. Verify the associated booking.  
5. Verify the booking is confirmed.  
6. Verify the event association.  
7. Check whether attendance already exists.  
8. Create the attendance record.  
9. Mark the ticket as USED.  
10. Return the verification result.

### **Successful Response**

```
{
  "success": true,
  "message": "Ticket verified successfully.",
  "data": {
    "result": "CHECKED_IN",
    "ticket_reference": "e8a1d7a0-1234-4567-8901-123456789012",
    "attendee": "John Doe",
    "ticket_type": "General",
    "checked_in_at": "2026-12-20T10:15:00+05:30"
  }
}
```

### **Already Used Response**

**Status:** 409

```
{
  "success": false,
  "message": "This ticket has already been used.",
  "data": {
    "result": "ALREADY_USED"
  }
}
```

### **Invalid Ticket Response**

```
{
  "success": false,
  "message": "Invalid ticket.",
  "data": {
    "result": "INVALID"
  }
}
```

### **Wrong Event Response**

```
{
  "success": false,
  "message": "This ticket belongs to another event.",
  "data": {
    "result": "WRONG_EVENT"
  }
}
```

## **12.2 Manual Booking ID Lookup**

**Method:** POST  
**Route:** `/api/attendance/manual-lookup/`  
**Access:** Authorized organizer

### **Request**

```
{
  "booking_reference": "b2e1d7a0-1234-4567-8901-123456789012",
  "event_id": 101
}
```

### **Response**

```
{
  "success": true,
  "data": {
    "booking_reference": "b2e1d7a0-1234-4567-8901-123456789012",
    "attendee": "John Doe",
    "tickets": [
      {
        "ticket_reference": "e8a1d7a0-1234-4567-8901-123456789012",
        "ticket_type": "General",
        "status": "ACTIVE"
      }
    ]
  }
}
```

Manual lookup must not bypass the normal ticket verification process.

## **12.3 Attendance Summary**

**Method:** GET  
**Route:** `/api/organizer/events/{event_id}/attendance/`  
**Access:** Event owner

### **Response**

```
{
  "success": true,
  "data": {
    "event_id": 101,
    "total_confirmed_tickets": 200,
    "checked_in_tickets": 85,
    "remaining_tickets": 115
  }
}
```

The counts must be calculated from database records.

# **13\. Dashboard Endpoints**

## **13.1 Organizer Dashboard**

**Method:** GET  
**Route:** `/api/organizer/dashboard/`  
**Access:** Organizer

### **Response**

```
{
  "success": true,
  "data": {
    "total_events": 5,
    "published_events": 3,
    "total_confirmed_tickets": 250,
    "total_check_ins": 120
  }
}
```

## **13.2 Organizer Event Registrations**

**Method:** GET  
**Route:** `/api/organizer/events/{event_id}/registrations/`  
**Access:** Event owner

### **Response**

```
{
  "success": true,
  "data": {
    "event_id": 101,
    "registrations": [
      {
        "booking_reference": "b2e1d7a0-1234-4567-8901-123456789012",
        "attendee": "John Doe",
        "ticket_type": "General",
        "quantity": 2,
        "status": "CONFIRMED"
      }
    ]
  }
}
```

Only authorized event-related information should be exposed.

## **13.3 Administrator Dashboard**

**Method:** GET  
**Route:** `/api/admin/dashboard/`  
**Access:** Administrator

### **Response**

```
{
  "success": true,
  "data": {
    "total_users": 500,
    "total_organizers": 20,
    "total_events": 45,
    "pending_events": 4,
    "published_events": 35
  }
}
```

## **13.4 User Management**

**Method:** GET  
**Route:** `/api/admin/users/`  
**Access:** Administrator

### **Response**

```
{
  "success": true,
  "data": {
    "users": [
      {
        "id": 12,
        "email": "john@example.com",
        "role": "ATTENDEE",
        "is_active": true
      }
    ]
  }
}
```

## **13.5 Activity Logs**

**Method:** GET  
**Route:** `/api/admin/activity-logs/`  
**Access:** Administrator

### **Response**

```
{
  "success": true,
  "data": {
    "logs": [
      {
        "action": "EVENT_APPROVED",
        "entity_type": "EVENT",
        "entity_id": "102",
        "description": "Event approved.",
        "created_at": "2026-12-06T12:00:00+05:30"
      }
    ]
  }
}
```

# **14\. Concurrency & Transaction Requirements**

## **14.1 Ticket Inventory Protection**

Ticket availability must be checked inside a database transaction.

Use:

* `transaction.atomic()`  
* `select_for_update()`  
* PostgreSQL row-level locks  
* Database constraints

The ticket category row must be locked before calculating whether sufficient inventory exists.

## **14.2 Temporary Inventory Holds**

For paid bookings:

1. Lock ticket inventory.  
2. Verify availability.  
3. Create a PENDING\_PAYMENT booking.  
4. Assign `hold_expires_at`.  
5. Commit the transaction.  
6. Create the Stripe Checkout Session.  
7. Confirm the booking only after verified payment.  
8. Release inventory if the hold expires or payment fails.

The inventory calculation must ignore expired reservations and release them safely.

## **14.3 Inventory Accounting**

Use the following calculation:

```
Available Quantity =
Total Quantity
- Confirmed Booking Quantity
- Active Pending Reservation Quantity
```

An active pending reservation is a PENDING\_PAYMENT booking whose hold has not expired.

The application must ensure that a booking is counted exactly once.

## **14.4 Payment Idempotency**

* Store Stripe event IDs.  
* Reject duplicate webhook processing.  
* Prevent multiple successful payment confirmations for the same booking.  
* Generate tickets only once.  
* Handle late payment events safely.

## **14.5 Attendance Idempotency**

* Lock the ticket record during check-in.  
* Create attendance and update ticket status atomically.  
* Enforce a unique constraint on `attendance_records.ticket_id`.  
* Return ALREADY\_USED for subsequent scans.

# **15\. Database Constraints & Integrity Rules**

The following constraints must be implemented through Django model constraints and PostgreSQL migrations where appropriate.

| Constraint | Requirement |
| ----- | ----- |
| Unique email | A user cannot register with an existing email |
| Unique slug | Event URLs must be unique |
| Unique booking reference | Booking identifiers cannot repeat |
| Unique ticket reference | Ticket identifiers cannot repeat |
| Unique Stripe event ID | Webhook events cannot be processed twice |
| Unique Stripe session ID | Checkout session identifiers cannot repeat |
| Unique Stripe payment intent | Payment intent identifiers cannot repeat |
| Unique attendance ticket | One ticket can have only one attendance record |
| Positive booking quantity | Booking quantity must be greater than zero |
| Nonnegative ticket price | Ticket price cannot be negative |
| Nonnegative inventory | Ticket quantity cannot be negative |
| Valid event dates | Event end must be after event start |
| Valid booking amount | Total must equal unit price multiplied by quantity |
| Ticket-event consistency | Ticket category must belong to the booking's event |
| Attendance-event consistency | Attendance event must match the ticket's booking event |

Some cross-table rules cannot be reliably enforced using ordinary CHECK constraints alone. They must also be validated in transactional application services.

# **16\. Data Deletion & Retention Rules**

* Users with existing bookings should not be casually hard-deleted.  
* Events with existing bookings should generally be cancelled or archived rather than deleted.  
* Ticket categories with dependent bookings should be deactivated rather than deleted.  
* Payment records should be retained for transaction history.  
* Attendance records should be retained for event reporting.  
* Activity logs should follow an appropriate retention policy.  
* Deletion operations must not break foreign-key relationships.

Use protected or restricted deletion behavior for important financial and ticketing records.

# **17\. Implementation Notes for the AI Coding Assistant**

The following instructions must be followed when implementing the schema.

1. Use Django models and migrations as the source of truth for database structure.  
2. Use PostgreSQL as the production relational database.  
3. Create a custom Django User model before the first database migration.  
4. Use `AbstractUser` with a unique email field and the agreed role choices.  
5. Use `settings.AUTH_USER_MODEL` for user foreign keys.  
6. Use UUIDs for public booking and ticket references.  
7. Use `DecimalField` for monetary values.  
8. Use timezone-aware timestamps.  
9. Use Django ORM for normal database queries.  
10. Use database transactions for booking and payment operations.  
11. Use `select_for_update()` for inventory and ticket check-in operations.  
12. Keep payment processing inside a dedicated service layer.  
13. Verify Stripe webhook signatures.  
14. Make payment webhook processing idempotent.  
15. Generate tickets only after valid booking confirmation.  
16. Ensure the number of generated tickets matches the booking quantity.  
17. Use unique database constraints to prevent duplicate check-ins.  
18. Enforce organizer ownership on every organizer operation.  
19. Enforce administrator permissions on moderation and user management.  
20. Do not trust frontend-supplied prices, booking totals, user IDs, or payment status.  
21. Do not introduce seat, match, or companion tables.  
22. Do not introduce Redis, Celery, WebSockets, or external notification providers without approval.  
23. Do not introduce Django REST Framework unless explicitly approved.  
24. Keep schema changes documented and migration-safe.

# **18\. Final Database Definition**

Eventra V1 requires ten primary application tables:

1. users  
2. organizer\_profiles  
3. events  
4. ticket\_types  
5. bookings  
6. payments  
7. payment\_webhook\_events  
8. tickets  
9. attendance\_records  
10. activity\_logs

These tables support the complete agreed event lifecycle:

**User Registration → Organizer Management → Event Creation → Ticket Configuration → Booking → Payment → Digital QR Ticket → Verification → Attendance**

The database must prioritize relational integrity, secure access, reliable inventory management, and prevention of duplicate operations.

**Important Scope Boundary:**

Eventra V1 is an event discovery, booking, ticketing, and attendance platform. It does not include seat maps, seat locking, matchmaking, companion pairing, or social matching functionality.

```

---

### Important schema decisions before coding

There are three particularly important decisions in this schema:

1. **One booking can generate multiple individual tickets.** For example, booking three tickets creates three QR tickets, each independently verifiable at the entrance.
2. **Temporary inventory holds are database-backed.** This protects ticket availability during Stripe checkout without needing Redis.
3. **Attendance is a separate record.** This preserves a check-in history and makes duplicate scans preventable through a unique ticket constraint.

One implementation detail to settle during the first database migration: use a custom Django User model from the beginning. Changing Django's user model after creating other migrations can be unnecessarily difficult.

The next logical development artifact would be `API.md` or a phase-by-phase implementation plan based on these three documents.
```

