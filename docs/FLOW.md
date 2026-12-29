

````
# Eventra — App Flow & User Journeys

**File:** FLOW.md  
**Project:** Eventra  
**Tagline:** Discover. Book. Experience.  
**Version:** 1.0  
**Application Type:** Django Web Application  
**Architecture:** Modular Monolithic Architecture  

---

# 1. Application Flow Overview

## 1.1 Product Overview

Eventra is an event discovery, booking, digital ticketing, and attendance management web application.

It connects attendees with event organizers through a centralized platform.

Attendees can discover events, view event information, reserve tickets, complete payments, and access digital QR tickets.

Organizers can create and manage events, configure ticket categories, monitor registrations, and verify attendees at the venue.

Administrators manage users, moderate events, and monitor platform activity.

## 1.2 Primary User Roles

Eventra has three primary user roles:

1. ATTENDEE
2. ORGANIZER
3. ADMIN

Each role has its own permitted routes, dashboard, and available actions.

## 1.3 High-Level Application Flow

```text
                       EVENTRA
                          |
              +-----------+-----------+
              |                       |
          PUBLIC AREA             AUTHENTICATION
              |                       |
       Discover Events          Register / Login
              |                       |
       View Event Details             |
              |                       |
       Select Ticket                  |
              |                       |
       Login Required? ---------------+
              |
       Create Booking
              |
       Free or Paid?
          /       \
       FREE       PAID
        |           |
    Confirmed    Stripe Checkout
        |           |
        |       Payment Verified
        |           |
        +-----+-----+
              |
       Generate QR Tickets
              |
       My Tickets
              |
       Venue Check-in
              |
       Attendance Recorded
````

Organizers and administrators follow separate management workflows.

# **2\. Complete Route Map**

The following route map defines the primary browser routes and logical API endpoints.

The frontend should use Django templates for page rendering, with JavaScript handling interactive operations where required.

## **2.1 Public Routes**

These routes are accessible without authentication.

| Route | Page | Purpose |
| ----- | ----- | ----- |
| `/` | Home | Eventra homepage |
| `/events/` | Discover Events | Browse published events |
| `/events/<slug>/` | Event Details | View complete event information |
| `/login/` | Login | Authenticate existing users |
| `/register/` | Register | Create a new attendee account |
| `/organizer/register/` | Organizer Registration | Register as an organizer |
| `/about/` | About | Information about Eventra |
| `/contact/` | Contact | Contact information |

### **Public Route Rules**

* Visitors can browse published events.  
* Visitors can view public event details.  
* Visitors can view available ticket categories and prices.  
* Visitors must authenticate before creating a booking.  
* Visitors cannot access dashboards, booking history, or digital tickets.

## **2.2 Authenticated Attendee Routes**

These routes require an authenticated user with the ATTENDEE role.

| Route | Page | Purpose |
| ----- | ----- | ----- |
| `/my-account/` | My Account | Attendee profile |
| `/my-bookings/` | My Bookings | View booking history |
| `/my-bookings/<reference>/` | Booking Details | View a specific booking |
| `/my-tickets/` | My Tickets | View confirmed tickets |
| `/my-tickets/<reference>/` | Digital Ticket | View QR ticket |
| `/checkout/<reference>/` | Checkout | Continue paid booking |

### **Attendee Route Rules**

* Attendees can access only their own bookings.  
* Attendees can access only their own tickets.  
* Attendees cannot access organizer or administrator dashboards.  
* Unconfirmed bookings must not display valid entry tickets.  
* A ticket marked USED must display its used status.

## **2.3 Organizer Routes**

These routes require an authenticated user with the ORGANIZER role.

| Route | Page | Purpose |
| ----- | ----- | ----- |
| `/organizer/dashboard/` | Organizer Dashboard | Event and registration overview |
| `/organizer/profile/` | Organizer Profile | Manage organization information |
| `/organizer/events/` | My Events | List managed events |
| `/organizer/events/create/` | Create Event | Create a new event |
| `/organizer/events/<id>/` | Event Overview | View event management details |
| `/organizer/events/<id>/edit/` | Edit Event | Update event information |
| `/organizer/events/<id>/tickets/` | Ticket Management | Configure ticket categories |
| `/organizer/events/<id>/registrations/` | Registrations | View attendee bookings |
| `/organizer/events/<id>/attendance/` | Attendance | View check-in information |
| `/organizer/scanner/` | QR Scanner | Verify digital tickets |

### **Organizer Route Rules**

* Organizers can manage only their own events.  
* Organizers cannot modify another organizer's event.  
* Organizers cannot approve or reject events.  
* Organizers cannot manually mark payments as successful.  
* Organizers can verify tickets only for events they manage.  
* Draft and rejected events must not appear in public discovery.

## **2.4 Administrator Routes**

These routes require an authenticated administrator.

| Route | Page | Purpose |
| ----- | ----- | ----- |
| `/admin/dashboard/` | Admin Dashboard | Platform overview |
| `/admin/users/` | User Management | View and manage accounts |
| `/admin/users/<id>/` | User Details | View account information |
| `/admin/events/` | Event Management | View all submitted events |
| `/admin/events/pending/` | Pending Events | Review submitted events |
| `/admin/events/<id>/review/` | Event Review | Approve or reject events |
| `/admin/activity-logs/` | Activity Logs | Review platform actions |

### **Administrator Route Rules**

* Only administrators can access administrative routes.  
* Administrators can review all events.  
* Administrators can approve or reject submitted events.  
* Administrators can manage user accounts and roles.  
* Administrative actions must be recorded in activity logs.

## **2.5 Authentication Redirect Rules**

| Situation | Expected Behavior |
| ----- | ----- |
| Unauthenticated user opens protected page | Redirect to login |
| User logs in successfully | Redirect to appropriate dashboard or requested page |
| Attendee opens organizer route | Show access denied |
| Organizer opens admin route | Show access denied |
| Attendee opens another user's booking | Show 404 or access denied |
| Organizer opens another organizer's event | Show 404 or access denied |
| Inactive account attempts login | Deny authentication |

After login, redirect according to the user's role:

* ATTENDEE → `/`  
* ORGANIZER → `/organizer/dashboard/`  
* ADMIN → `/admin/dashboard/`

If an unauthenticated user was redirected to login while attempting a booking, return them to the intended booking flow after successful authentication.

# **3\. Attendee User Journeys**

## **3.1 Journey 1 — Discover Events**

**Goal:** Allow visitors and attendees to explore available events.

### **Steps**

1. User opens the Eventra homepage.  
2. Homepage displays the main navigation and search bar.  
3. Featured and upcoming published events are displayed.  
4. User browses event categories.  
5. User searches by event title or relevant keyword.  
6. User applies available filters.  
7. User selects an event card.  
8. Event details page opens.

### **Expected Result**

The user can explore published events and access their details without logging in.

### **Important Rules**

* Only published events appear in public discovery.  
* Draft, pending-review, and rejected events remain hidden.  
* Search and filters must operate on available event information.  
* Events should be displayed with accurate dates, venues, categories, and images.

## **3.2 Journey 2 — View Event Details**

**Goal:** Help users understand an event before booking.

### **Steps**

1. User opens an event details page.  
2. Event banner and title are displayed.  
3. User views the event description.  
4. User checks the venue and event schedule.  
5. User reviews organizer information.  
6. User views available ticket categories.  
7. User compares ticket prices and availability.  
8. User selects a ticket category.  
9. User chooses the required quantity.  
10. User proceeds to booking.

### **Expected Result**

The user reaches the booking process with the selected ticket category and quantity.

### **Important Rules**

* Ticket availability should be retrieved from the backend.  
* Ticket prices must come from the database.  
* The frontend must not determine the final booking amount.  
* Sold-out or inactive ticket categories must not be bookable.

## **3.3 Journey 3 — Register an Account**

**Goal:** Allow a new attendee to create an Eventra account.

### **Steps**

1. User opens the registration page.  
2. User enters their first name.  
3. User enters their last name.  
4. User enters their email address.  
5. User creates a password.  
6. User submits the registration form.  
7. Backend validates the submitted information.  
8. Backend checks whether the email is already registered.  
9. Password is processed through Django's password hashing system.  
10. User account is created with the ATTENDEE role.  
11. Success message is displayed.  
12. User can log in.

### **Expected Result**

A new attendee account is created successfully.

### **Important Rules**

* Email addresses must be unique.  
* Passwords must never be stored as plaintext.  
* Public registration must not allow users to assign themselves ADMIN privileges.  
* Invalid information must return useful validation messages.

## **3.4 Journey 4 — Login**

**Goal:** Authenticate an existing user.

### **Steps**

1. User opens the login page.  
2. User enters their email and password.  
3. User submits the form.  
4. Django validates the credentials.  
5. Backend checks account status.  
6. Django creates an authenticated session.  
7. User is redirected according to their role.

### **Expected Result**

The user enters the appropriate section of Eventra.

### **Role-Based Redirect**

* Attendee → Homepage  
* Organizer → Organizer Dashboard  
* Administrator → Admin Dashboard

## **3.5 Journey 5 — Book Free Tickets**

**Goal:** Allow attendees to reserve tickets without making a payment.

### **Steps**

1. Attendee opens a published event.  
2. Attendee selects a free ticket category.  
3. Attendee chooses the ticket quantity.  
4. Attendee clicks Book Now.  
5. Backend validates authentication.  
6. Backend verifies event and ticket availability.  
7. Backend begins a database transaction.  
8. Backend locks the relevant ticket inventory row.  
9. Backend checks available inventory again.  
10. Backend creates the booking.  
11. Booking status becomes CONFIRMED.  
12. Backend generates the required number of digital tickets.  
13. QR codes are generated for individual tickets.  
14. Confirmation message is displayed.  
15. Attendee opens My Tickets.  
16. Attendee views the digital QR tickets.

### **Expected Result**

The booking is confirmed and the attendee receives valid digital tickets.

### **Important Rules**

* Free bookings do not require Stripe.  
* Booking quantity cannot exceed available inventory.  
* Ticket generation must match the booking quantity.  
* Duplicate requests must not create duplicate bookings or tickets.

## **3.6 Journey 6 — Book Paid Tickets**

**Goal:** Allow attendees to purchase tickets through Stripe Test Mode.

### **Steps**

1. Attendee opens a published event.  
2. Attendee selects a paid ticket category.  
3. Attendee chooses the ticket quantity.  
4. Attendee clicks Book Now.  
5. Backend validates the booking request.  
6. Backend locks the ticket inventory row.  
7. Backend checks available inventory.  
8. Backend creates a PENDING\_PAYMENT booking.  
9. Backend creates a temporary inventory reservation.  
10. Backend assigns a reservation expiry time.  
11. Backend commits the booking transaction.  
12. Backend creates a Stripe Checkout Session.  
13. Attendee is redirected to Stripe Checkout.  
14. Attendee completes the test payment.  
15. Stripe sends a webhook to Eventra.  
16. Eventra verifies the webhook signature.  
17. Backend verifies the payment details.  
18. Payment status becomes SUCCEEDED.  
19. Booking status becomes CONFIRMED.  
20. Individual tickets are generated.  
21. QR codes are generated.  
22. Attendee is redirected to the confirmation page.  
23. Attendee can access the tickets through My Tickets.

### **Expected Result**

A verified payment results in one confirmed booking and the correct number of digital tickets.

### **Important Rules**

* The backend calculates the payment amount.  
* The browser cannot determine or modify the final amount.  
* A successful redirect from Stripe is not sufficient proof of payment.  
* The webhook is the trusted payment confirmation mechanism.  
* Ticket generation must be idempotent.

## **3.7 Journey 7 — View Booking History**

**Goal:** Allow attendees to review their previous and current bookings.

### **Steps**

1. Attendee logs in.  
2. Attendee opens My Bookings.  
3. Backend retrieves bookings belonging to the authenticated user.  
4. Bookings are displayed with event and ticket information.  
5. Attendee selects a booking.  
6. Booking details page opens.  
7. Attendee reviews the booking reference, quantity, amount, and status.

### **Expected Result**

The attendee can review their own booking history.

### **Important Rules**

* Users cannot access another attendee's booking.  
* Pending and failed bookings must display their correct status.  
* Unconfirmed bookings must not show valid QR tickets.

## **3.8 Journey 8 — View Digital QR Tickets**

**Goal:** Allow attendees to access their confirmed tickets.

### **Steps**

1. Attendee logs in.  
2. Attendee opens My Tickets.  
3. Backend retrieves the attendee's tickets.  
4. Confirmed tickets are displayed.  
5. Attendee selects a ticket.  
6. Digital ticket page opens.  
7. Event information is displayed.  
8. Ticket category and booking information are displayed.  
9. QR code is displayed.  
10. Attendee presents the QR code at the event venue.

### **Expected Result**

The attendee can access a digital ticket that can be verified by an authorized organizer.

### **Important Rules**

* Only confirmed bookings generate valid tickets.  
* Every ticket has a unique reference.  
* Each individual ticket has its own QR code.  
* USED tickets must display their used status.  
* QR codes must not expose sensitive attendee information.

# **4\. Organizer User Journeys**

## **4.1 Journey 9 — Organizer Registration**

**Goal:** Allow an organization or event host to join Eventra.

### **Steps**

1. User opens Organizer Registration.  
2. User enters account information.  
3. User provides organization name.  
4. User provides organization description.  
5. User enters contact email.  
6. User submits the form.  
7. Backend validates the information.  
8. User account is created with the ORGANIZER role.  
9. Organizer profile is created.  
10. User logs in.  
11. Organizer Dashboard becomes accessible.

### **Expected Result**

The organizer receives access to event management functionality.

### **Important Rules**

* An organizer profile must be associated with one user.  
* Public registration must not create an administrator account.  
* Organizer profile ownership must be verified on every update.

## **4.2 Journey 10 — Organizer Dashboard**

**Goal:** Give organizers an overview of their events and registrations.

### **Steps**

1. Organizer logs in.  
2. Organizer opens the dashboard.  
3. Backend identifies the organizer profile.  
4. Backend retrieves the organizer's events.  
5. Dashboard displays event statistics.  
6. Organizer views total events.  
7. Organizer views published events.  
8. Organizer views confirmed ticket registrations.  
9. Organizer views attendance statistics.  
10. Organizer navigates to event management.

### **Expected Result**

Organizer receives a centralized overview of their event activities.

### **Important Rules**

* Statistics must include only events owned by the logged-in organizer.  
* Dashboard information must be retrieved from the database.  
* Unrelated organizer data must never be exposed.

## **4.3 Journey 11 — Create an Event**

**Goal:** Allow organizers to publish events through Eventra.

### **Steps**

1. Organizer opens My Events.  
2. Organizer selects Create Event.  
3. Event creation form opens.  
4. Organizer enters event title.  
5. Organizer enters event description.  
6. Organizer selects event category.  
7. Organizer enters venue details.  
8. Organizer selects event start and end times.  
9. Organizer enters event capacity.  
10. Organizer uploads an event banner.  
11. Organizer saves the event.  
12. Backend validates the information.  
13. Event is stored with DRAFT status.  
14. Organizer can review the event.  
15. Organizer submits the event for administrator review.  
16. Event status changes to PENDING\_REVIEW.

### **Expected Result**

A complete event is submitted for review.

### **Important Rules**

* The event must belong to the logged-in organizer.  
* Event end time must be later than start time.  
* Capacity must be positive.  
* Uploaded images must pass file validation.  
* An event must not become publicly visible before approval.

## **4.4 Journey 12 — Manage an Existing Event**

**Goal:** Allow organizers to maintain their event information.

### **Steps**

1. Organizer opens My Events.  
2. Organizer selects an event.  
3. Event overview page opens.  
4. Organizer selects Edit Event.  
5. Existing event information is displayed.  
6. Organizer changes permitted fields.  
7. Organizer saves changes.  
8. Backend verifies event ownership.  
9. Backend validates the changes.  
10. Updated event information is saved.

### **Expected Result**

The organizer can manage their own event.

### **Important Rules**

* Organizers cannot edit events owned by other organizers.  
* Review fields cannot be modified by organizers.  
* Changes must not invalidate existing bookings.  
* Inventory cannot be reduced below confirmed and active reserved quantities.

## **4.5 Journey 13 — Configure Ticket Categories**

**Goal:** Allow organizers to create and manage ticket types.

### **Steps**

1. Organizer opens an event.  
2. Organizer navigates to Ticket Management.  
3. Organizer selects Add Ticket Category.  
4. Organizer enters ticket name.  
5. Organizer enters ticket description.  
6. Organizer enters ticket price.  
7. Organizer enters available quantity.  
8. Organizer optionally configures sales start and end times.  
9. Organizer saves the ticket category.  
10. Backend validates the information.  
11. Ticket category is associated with the event.  
12. Updated ticket information appears in the dashboard.

### **Expected Result**

Attendees can view and select the available ticket categories once the event is published.

### **Important Rules**

* Ticket categories must belong to the organizer's event.  
* Price cannot be negative.  
* Inventory cannot be negative.  
* Ticket quantity cannot be reduced below confirmed and active reservations.  
* Existing bookings retain their original price.

## **4.6 Journey 14 — View Event Registrations**

**Goal:** Allow organizers to monitor attendee bookings.

### **Steps**

1. Organizer opens the dashboard.  
2. Organizer selects an event.  
3. Organizer opens Registrations.  
4. Backend retrieves bookings for that event.  
5. Organizer views attendee information permitted for event operations.  
6. Organizer reviews ticket categories.  
7. Organizer reviews booking quantities.  
8. Organizer reviews booking statuses.

### **Expected Result**

The organizer can monitor registrations for their event.

### **Important Rules**

* Only bookings belonging to the organizer's event are displayed.  
* Sensitive payment details must not be exposed.  
* Pending bookings must not be counted as confirmed registrations.

## **4.7 Journey 15 — Verify QR Tickets**

**Goal:** Allow organizers to verify attendee tickets at the event venue.

### **Steps**

1. Organizer logs in.  
2. Organizer opens the QR Scanner.  
3. Organizer selects the event being managed.  
4. Browser requests camera permission.  
5. QR scanner becomes active.  
6. Attendee presents a digital ticket.  
7. Scanner reads the QR code.  
8. Ticket reference is submitted to the backend.  
9. Backend verifies organizer ownership of the event.  
10. Backend retrieves the ticket.  
11. Backend checks booking confirmation.  
12. Backend checks ticket-event association.  
13. Backend checks ticket status.  
14. Backend records attendance if valid.  
15. Ticket status changes to USED.  
16. Scanner displays the verification result.

### **Expected Result**

A valid ticket is accepted and attendance is recorded.

### **Verification Results**

| Result | Scanner Display | Action |
| ----- | ----- | ----- |
| CHECKED\_IN | Green success state | Allow entry |
| ALREADY\_USED | Amber warning state | Prevent duplicate entry |
| INVALID | Red error state | Deny entry |
| WRONG\_EVENT | Red error state | Deny entry |
| UNCONFIRMED | Red error state | Deny entry |

### **Important Rules**

* Only authorized organizers can verify tickets for their own events.  
* Ticket validation must happen on the backend.  
* A ticket can be checked in only once.  
* Ticket status and attendance creation must be updated atomically.  
* A QR code must not be accepted solely because it contains a recognizable ticket reference.

## **4.8 Journey 16 — Manual Booking Lookup**

**Goal:** Provide an alternative when QR scanning is unavailable.

### **Steps**

1. Organizer opens the QR Scanner page.  
2. Organizer selects the relevant event.  
3. Organizer chooses Manual Lookup.  
4. Organizer enters the booking reference.  
5. Backend verifies organizer ownership.  
6. Backend retrieves the booking.  
7. Booking details and associated tickets are displayed.  
8. Organizer selects the appropriate unused ticket.  
9. Normal ticket verification is performed.  
10. Attendance is recorded if the ticket is valid.

### **Expected Result**

The organizer can verify a valid ticket without scanning its QR code.

### **Important Rules**

* Manual lookup must not bypass ticket validation.  
* Only confirmed bookings are eligible.  
* Each ticket must be checked in independently.  
* Already-used tickets must remain rejected.

# **5\. Administrator User Journeys**

## **5.1 Journey 17 — Administrator Dashboard**

**Goal:** Provide a platform-wide overview.

### **Steps**

1. Administrator logs in.  
2. Administrator opens the Admin Dashboard.  
3. Backend verifies ADMIN permissions.  
4. Dashboard retrieves platform statistics.  
5. Administrator views total users.  
6. Administrator views total organizers.  
7. Administrator views total events.  
8. Administrator views pending event submissions.  
9. Administrator navigates to user or event management.

### **Expected Result**

Administrator can monitor platform activity from one place.

## **5.2 Journey 18 — Review and Approve an Event**

**Goal:** Allow administrators to moderate submitted events.

### **Steps**

1. Administrator opens Pending Events.  
2. Backend retrieves events with PENDING\_REVIEW status.  
3. Administrator selects an event.  
4. Event details are displayed.  
5. Administrator reviews the description.  
6. Administrator reviews event category and venue.  
7. Administrator checks event schedule and ticket information.  
8. Administrator selects Approve.  
9. Backend verifies administrator permissions.  
10. Event status changes to PUBLISHED.  
11. Review details are recorded.  
12. Activity log is created.  
13. Event becomes visible in public discovery.

### **Expected Result**

The approved event becomes available to attendees.

## **5.3 Journey 19 — Reject an Event**

**Goal:** Allow administrators to reject unsuitable or incomplete submissions.

### **Steps**

1. Administrator opens Pending Events.  
2. Administrator selects an event.  
3. Administrator reviews its information.  
4. Administrator selects Reject.  
5. Administrator provides a rejection reason.  
6. Backend validates the decision.  
7. Event status changes to REJECTED.  
8. Rejection reason is saved.  
9. Activity log is created.  
10. Event remains unavailable in public discovery.

### **Expected Result**

The event is rejected and its status is visible to the organizer.

### **Important Rules**

* Rejection reason must be recorded.  
* Only administrators can reject events.  
* Rejected events must not appear publicly.  
* Rejected events must not be bookable.

## **5.4 Journey 20 — Manage Users**

**Goal:** Allow administrators to manage platform accounts.

### **Steps**

1. Administrator opens User Management.  
2. Backend retrieves user records.  
3. Administrator searches or filters users.  
4. Administrator selects a user.  
5. User details are displayed.  
6. Administrator performs an authorized action.  
7. Backend validates permissions.  
8. User record is updated.  
9. Activity log is recorded.

### **Expected Result**

Administrators can manage accounts while maintaining access restrictions.

## **5.5 Journey 21 — Review Activity Logs**

**Goal:** Allow administrators to monitor important platform actions.

### **Steps**

1. Administrator opens Activity Logs.  
2. Backend retrieves recorded platform actions.  
3. Administrator views action type.  
4. Administrator views the responsible user.  
5. Administrator views related entity information.  
6. Administrator reviews timestamps.  
7. Administrator filters records when required.

### **Expected Result**

Important platform activity is available for administrative review.

# **6\. Edge Cases & Failure Handling**

This section defines how Eventra must behave when a user journey cannot be completed normally.

The application must provide understandable feedback and preserve database consistency.

## **6.1 Authentication Failures**

### **Invalid Login Credentials**

**Scenario:** User enters an incorrect email or password.

Expected behavior:

* Authentication is denied.  
* No session is created.  
* A clear error message is displayed.  
* Sensitive authentication details are not revealed.

### **Duplicate Registration**

**Scenario:** User attempts to register with an existing email.

Expected behavior:

* Account creation is rejected.  
* Existing account remains unchanged.  
* User is informed that the email is already registered.

### **Unauthorized Route Access**

**Scenario:** User attempts to access a route outside their role.

Expected behavior:

* Backend denies access.  
* Protected information is not returned.  
* User receives an access-denied response or appropriate redirect.

## **6.2 Event Discovery & Availability Failures**

### **Event Not Found**

**Scenario:** User opens an invalid event URL.

Expected behavior:

* Display a 404 page.  
* Do not expose private or unpublished event information.

### **Event Not Published**

**Scenario:** Visitor attempts to access a draft or pending-review event.

Expected behavior:

* Public access is denied.  
* Event remains hidden from discovery.

### **Ticket Sold Out**

**Scenario:** User selects a ticket category with no available inventory.

Expected behavior:

* Booking is rejected.  
* No booking is confirmed.  
* User sees a sold-out message.  
* Other available ticket categories remain accessible.

### **Ticket Sales Not Open**

**Scenario:** User attempts to book before the sales start time or after sales have ended.

Expected behavior:

* Booking is rejected.  
* Ticket availability is displayed accurately.  
* No inventory is reserved.

## **6.3 Booking & Inventory Failures**

### **Insufficient Inventory**

**Scenario:** User requests more tickets than are available.

Expected behavior:

* Backend rechecks inventory inside a database transaction.  
* Booking is rejected.  
* No partial booking is created.  
* User is informed about the available quantity.

### **Concurrent Ticket Booking**

**Scenario:** Two or more attendees attempt to book the final available tickets simultaneously.

Expected behavior:

1. First request obtains the inventory row lock.  
2. Backend checks available inventory.  
3. First booking reserves the required quantity.  
4. Transaction commits.  
5. Next request obtains the lock.  
6. Backend recalculates inventory.  
7. If inventory is insufficient, the second request is rejected.

The system must never allow confirmed or actively reserved quantities to exceed total inventory.

### **Duplicate Booking Submission**

**Scenario:** User double-clicks Book Now or refreshes the request.

Expected behavior:

* Prevent accidental duplicate processing where possible.  
* Use an idempotency mechanism for booking creation.  
* Do not generate duplicate tickets.  
* Return the existing booking result when the same idempotent request is retried.

### **Expired Inventory Reservation**

**Scenario:** Attendee starts a paid booking but does not complete payment before the reservation expires.

Expected behavior:

1. Booking remains PENDING\_PAYMENT until expiry.  
2. Reservation expiry time is checked.  
3. Booking becomes EXPIRED.  
4. Reserved inventory is released.  
5. Ticket availability is recalculated.  
6. User is informed that the reservation expired.  
7. A new booking may be created if inventory remains.

Expired reservations must not continue consuming inventory.

### **Important Scope Clarification**

Eventra does not have seat-level reservation.

The expiry process applies to ticket inventory reservations, not individual seats.

## **6.4 Payment Failures**

### **Stripe Checkout Session Creation Failure**

**Scenario:** Eventra cannot create a Stripe Checkout Session.

Expected behavior:

* Booking must not be confirmed.  
* User receives an understandable error.  
* Temporary inventory reservation is released or expires according to the defined reservation policy.  
* Failure is recorded for troubleshooting.

### **Payment Declined**

**Scenario:** Stripe reports an unsuccessful payment.

Expected behavior:

* Payment status becomes FAILED.  
* Booking is not confirmed.  
* No valid tickets are generated.  
* Inventory is released according to the reservation policy.  
* User can attempt a new booking if tickets remain available.

### **User Closes Checkout**

**Scenario:** Attendee leaves Stripe Checkout without completing payment.

Expected behavior:

* Booking remains pending until reservation expiry.  
* No confirmed tickets are generated.  
* Inventory is released after expiry.  
* User can start a new booking if inventory is available.

### **Payment Successful but Browser Redirect Fails**

**Scenario:** Payment succeeds, but the attendee closes the browser before returning to Eventra.

Expected behavior:

* Stripe webhook processes the payment independently.  
* Payment is verified server-side.  
* Booking becomes CONFIRMED.  
* Tickets are generated.  
* User can later view tickets through My Tickets.

### **Duplicate Stripe Webhook**

**Scenario:** Stripe sends the same webhook event more than once.

Expected behavior:

* Event ID is checked against payment\_webhook\_events.  
* Already processed events are not processed again.  
* Duplicate tickets are not generated.  
* Booking remains in the correct state.

### **Payment Arrives After Reservation Expiry**

**Scenario:** Payment is successful after the temporary inventory reservation has expired.

Expected behavior:

* The payment must not automatically create an overbooked confirmed booking.  
* Backend checks the booking and inventory state.  
* Payment and booking are reconciled through a safe server-side process.  
* If the booking cannot be fulfilled, the payment must be flagged for appropriate handling.  
* Do not silently mark an unavailable booking as confirmed.

The exact refund or manual reconciliation procedure must follow the payment policy adopted for deployment.

## **6.5 Ticket & QR Failures**

### **Invalid QR Code**

**Scenario:** QR code contains an unknown or malformed ticket reference.

Expected behavior:

* Verification fails.  
* No attendance record is created.  
* Scanner displays INVALID.

### **QR Code Belongs to Another Event**

**Scenario:** Attendee presents a ticket for a different event.

Expected behavior:

* Backend compares ticket event with the selected event.  
* Verification is rejected.  
* Scanner displays WRONG\_EVENT.

### **Already-Used Ticket**

**Scenario:** Attendee presents a ticket that was previously checked in.

Expected behavior:

* Existing attendance record is detected.  
* No new attendance record is created.  
* Scanner displays ALREADY\_USED.

### **Unconfirmed Booking**

**Scenario:** QR code is presented for a pending or failed booking.

Expected behavior:

* Verification is rejected.  
* No attendance is recorded.  
* Scanner displays UNCONFIRMED or INVALID.

### **Concurrent QR Scans**

**Scenario:** Two organizers or scanning devices attempt to verify the same ticket simultaneously.

Expected behavior:

1. First request locks the ticket row.  
2. Backend validates the ticket.  
3. Attendance record is created.  
4. Ticket status changes to USED.  
5. Transaction commits.  
6. Second request obtains the lock.  
7. Backend detects the existing attendance record.  
8. Second request returns ALREADY\_USED.

Only one successful check-in is permitted.

### **Camera Permission Denied**

**Scenario:** User denies camera access in the browser.

Expected behavior:

* Scanner displays a camera permission message.  
* User can retry granting permission.  
* Manual Booking ID lookup remains available.

### **Camera Not Available**

**Scenario:** Device does not have a working camera or browser cannot access it.

Expected behavior:

* Display a camera unavailable message.  
* Do not crash the scanner page.  
* Provide manual lookup as an alternative.

## **6.6 Event Cancellation**

### **Organizer Cancels an Event**

**Scenario:** Organizer needs to cancel an already published event.

Expected behavior:

1. Organizer opens the event management page.  
2. Organizer selects the cancellation action.  
3. Backend verifies event ownership.  
4. Backend changes event status to CANCELLED.  
5. Event is removed from public discovery.  
6. New bookings are disabled.  
7. Existing bookings and payment records remain preserved.  
8. Cancellation is recorded in activity\_logs.

### **Existing Attendee Bookings**

When an event is cancelled:

* Existing bookings must not be deleted.  
* Existing payment records must not be deleted.  
* Existing tickets must no longer be treated as valid for entry.  
* Ticket verification must reject tickets associated with the cancelled event.  
* Attendees must see the event's cancelled status.

### **Refund Handling**

V1 does not include an automated refund system or organizer payout functionality.

If a paid event is cancelled:

* Payment history must be preserved.  
* The booking must not be silently deleted.  
* Refund decisions must follow the platform's adopted cancellation policy.  
* Any manually processed refund must be handled through an authorized process.  
* Do not claim that a payment has been refunded unless the payment provider confirms it.

## **6.7 Administrator Moderation Failures**

### **Event Rejected**

**Scenario:** Administrator rejects an event.

Expected behavior:

* Event status becomes REJECTED.  
* Rejection reason is stored.  
* Event remains hidden from public discovery.  
* Organizer can view the rejection status.  
* Activity log records the decision.

### **Event Already Reviewed**

**Scenario:** Administrator attempts to review an event that has already been approved or rejected.

Expected behavior:

* Backend checks the current event state.  
* Invalid state transitions are rejected.  
* Existing review information is preserved.

### **Unauthorized Moderation**

**Scenario:** Organizer attempts to approve their own event.

Expected behavior:

* Backend denies the action.  
* Event status remains unchanged.  
* Unauthorized action may be recorded where appropriate.

## **6.8 Organizer Management Failures**

### **Organizer Accesses Another Organizer's Event**

Expected behavior:

* Backend verifies ownership.  
* Access is denied.  
* No event information is modified.

### **Organizer Reduces Ticket Inventory Below Existing Bookings**

Expected behavior:

* Update is rejected.  
* Existing confirmed and active reserved tickets are preserved.  
* Organizer receives an explanation.

### **Invalid Event Information**

Expected behavior:

* Backend validates required fields.  
* Invalid dates, missing titles, negative capacity, or invalid image uploads are rejected.  
* Existing saved information remains unchanged.

# **7\. Loading, Empty & Success States**

Every major page should provide appropriate loading, empty, error, and success states.

## **7.1 Attendee Pages**

| Page | Empty State |
| ----- | ----- |
| Discover Events | No events found |
| Search Results | No matching events |
| My Bookings | No bookings yet |
| My Tickets | No confirmed tickets yet |

## **7.2 Organizer Pages**

| Page | Empty State |
| ----- | ----- |
| Organizer Dashboard | No events created yet |
| My Events | Create your first event |
| Ticket Management | No ticket categories added |
| Registrations | No registrations yet |
| Attendance | No check-ins recorded |

## **7.3 Administrator Pages**

| Page | Empty State |
| ----- | ----- |
| User Management | No matching users |
| Pending Events | No events awaiting review |
| Activity Logs | No activity records found |

## **7.4 Feedback States**

Use consistent interface feedback:

* Loading: operation is processing.  
* Success: operation completed.  
* Warning: action needs attention.  
* Error: operation failed.  
* Empty: no records are available.

Examples:

* Event created successfully.  
* Booking confirmed.  
* Payment processing.  
* Payment failed.  
* Ticket verified successfully.  
* Ticket already used.  
* Event submitted for review.  
* Event rejected.

# **8\. Navigation & Interface Flow**

## **8.1 Public Navigation**

Recommended main navigation:

```
EVENTRA LOGO
    |
    +---- Home
    |
    +---- Discover Events
    |
    +---- Categories
    |
    +---- About
    |
    +---- Login
    |
    +---- Sign Up
```

## **8.2 Attendee Navigation**

```
EVENTRA LOGO
    |
    +---- Home
    |
    +---- Discover
    |
    +---- My Bookings
    |
    +---- My Tickets
    |
    +---- My Account
    |
    +---- Logout
```

## **8.3 Organizer Navigation**

```
ORGANIZER DASHBOARD
    |
    +---- Overview
    |
    +---- My Events
    |       |
    |       +---- Create Event
    |       +---- Edit Event
    |       +---- Event Overview
    |
    +---- Ticket Management
    |
    +---- Registrations
    |
    +---- QR Scanner
    |
    +---- Attendance
    |
    +---- Organizer Profile
    |
    +---- Logout
```

## **8.4 Administrator Navigation**

```
ADMIN DASHBOARD
    |
    +---- Overview
    |
    +---- User Management
    |
    +---- Event Management
    |       |
    |       +---- Pending Events
    |       +---- Approved Events
    |       +---- Rejected Events
    |
    +---- Activity Logs
    |
    +---- Logout
```

# **9\. Important Application State Rules**

The application must maintain consistent state across all pages.

## **9.1 Booking State**

* A booking starts as PENDING\_PAYMENT for paid reservations.  
* A valid free booking becomes CONFIRMED.  
* A paid booking becomes CONFIRMED only after verified payment.  
* A failed payment must not generate valid tickets.  
* An expired reservation must release inventory.  
* A cancelled booking must not be treated as valid for entry.

## **9.2 Payment State**

* Payment status must be updated by trusted backend processing.  
* Browser redirects must not determine payment success.  
* Stripe webhook events must be processed idempotently.  
* Duplicate events must not generate duplicate tickets.

## **9.3 Ticket State**

* Tickets are generated only for confirmed bookings.  
* Every ticket has a unique reference.  
* Every ticket can be used only once.  
* Ticket status changes must be protected by database transactions.

## **9.4 Attendance State**

* Attendance is recorded only after successful ticket verification.  
* One ticket can have at most one attendance record.  
* Attendance must be linked to the correct event.  
* Unauthorized users cannot record check-ins.

## **9.5 Event State**

* Draft events are private.  
* Pending events await review.  
* Published events are publicly discoverable.  
* Rejected events are not publicly discoverable.  
* Cancelled events cannot receive new bookings.  
* Completed events remain available for historical records.

# **10\. Features Explicitly Outside V1**

The following workflows are not part of the agreed Eventra V1 scope.

They must not be implemented unless explicitly approved in a future requirement update.

## **10.1 Seat-Level Reservation**

Not included:

* Interactive seat maps.  
* Selecting individual seats.  
* Temporary seat locks.  
* Seat availability indicators.  
* Seat allocation and seat numbers.

Eventra uses ticket-category inventory rather than seat-level inventory.

Temporary reservations apply to ticket quantities only.

## **10.2 Companion & Matchmaking**

Not included:

* Companion requests.  
* Accepting or rejecting companion requests.  
* Attendee matching.  
* Match states.  
* Companion states.  
* Social pairing.

Therefore, rejected companion requests are not an applicable V1 failure scenario.

## **10.3 Advanced Event Operations**

Not included in the initial implementation:

* Dedicated volunteer operations application.  
* Advanced crowd-flow management.  
* Guest-list invitation management.  
* Artist application and mentorship workflows.  
* Multi-venue operational coordination.  
* Advanced real-time analytics.

These can be considered for future versions without changing the agreed V1 architecture.

## **10.4 Automated Notification Infrastructure**

No external SMS, push notification, or email notification provider is confirmed for V1.

Do not introduce a third-party notification integration without approval.

Basic success, error, and status feedback must still be displayed within the web application.

# **11\. End-to-End System Journey**

The complete Eventra V1 journey is summarized below.

```
                         EVENTRA
                            |
                +-----------+-----------+
                |                       |
             ATTENDEE                ORGANIZER
                |                       |
          Discover Events          Register Account
                |                       |
          View Event Details       Organizer Dashboard
                |                       |
          Select Ticket            Create Event
                |                       |
          Create Booking           Configure Tickets
                |                       |
          Free / Paid Booking      Submit for Review
                |                       |
          Confirm Booking          Admin Approval
                |                       |
          Generate QR Tickets     Publish Event
                |                       |
          Access My Tickets       Monitor Registrations
                |                       |
          Visit Event             Open QR Scanner
                |                       |
          Present QR Code         Verify Ticket
                |                       |
          Entry Verification <---- Attendance Recorded
                |
          Attend Event
```

Administrator moderation operates alongside this journey:

```
                    ADMINISTRATOR
                          |
                    Admin Dashboard
                          |
                  Review Pending Events
                          |
                   +------+------+
                   |             |
                APPROVE        REJECT
                   |             |
                PUBLISHED     REJECTED
                   |             |
              Public Listing   Hidden from
                   |           Discovery
                   |
              Attendee Booking
```

# **12\. Final Implementation Instructions**

The AI coding assistant must follow these rules when implementing FLOW.md:

1. Implement all routes according to the three user roles.  
2. Keep public, attendee, organizer, and administrator navigation separate.  
3. Enforce authentication and role permissions on the backend.  
4. Enforce organizer ownership for all event-related operations.  
5. Keep event moderation under administrator control.  
6. Use published events for public discovery.  
7. Implement free and paid booking workflows.  
8. Use PostgreSQL transactions for ticket inventory reservations.  
9. Handle concurrent booking requests safely.  
10. Implement temporary inventory holds for paid bookings.  
11. Release expired reservations correctly.  
12. Verify Stripe payments through signed webhooks.  
13. Generate individual QR tickets after booking confirmation.  
14. Prevent duplicate ticket generation.  
15. Validate QR tickets on the backend.  
16. Prevent duplicate attendance records.  
17. Support manual Booking ID lookup as an alternative to QR scanning.  
18. Preserve booking and payment history when an event is cancelled.  
19. Reject tickets belonging to cancelled events.  
20. Provide appropriate loading, empty, success, and error states.  
21. Do not implement seat maps or seat-level locking.  
22. Do not implement companion requests or matchmaking.  
23. Do not introduce unapproved notification providers or additional infrastructure.  
24. Keep all workflows consistent with PRD.md, TRD.md, and SCHEMA.md.

# **13\. Final Product Flow Definition**

Eventra V1 must support the following complete lifecycle:

**DISCOVER → EXPLORE → BOOK → PAY → CONFIRM → GENERATE TICKET → VERIFY → RECORD ATTENDANCE**

For organizers:

**REGISTER → CREATE EVENT → CONFIGURE TICKETS → SUBMIT FOR REVIEW → PUBLISH → MANAGE → VERIFY ATTENDEES**

For administrators:

**LOGIN → MONITOR → REVIEW EVENTS → APPROVE/REJECT → MANAGE USERS → AUDIT ACTIVITY**

These are the authoritative V1 user journeys for Eventra.

All future implementation phases must follow these workflows unless the product requirements are formally updated.