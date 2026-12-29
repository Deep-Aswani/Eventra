# **Eventra — Product Requirements Document (PRD)**

**Product Name:** Eventra  
**Tagline:** Discover. Book. Experience.  
**Product Type:** Web Application  
**Document:** Product Requirements Document  
**Version:** 1.0  
**Project Stage:** MCA Capstone Project – Phase 1

---

# **1\. Product Overview & Core Goal**

## **1.1 Product Overview**

Eventra is a web-based event discovery, booking, and management platform designed to bring event organizers and attendees together through a single platform.

It allows organizations, clubs, societies, institutions, and other event organizers to create and manage events, publish event information, configure ticket categories, and monitor registrations.

Attendees can explore upcoming events, view event details, book free or paid tickets, and access digital tickets containing unique QR codes. These QR codes can be scanned at the venue to verify tickets and record attendance.

Eventra aims to simplify the complete event experience, from discovering an event to successfully attending it.

The platform takes inspiration from real-world event ecosystems such as **Abhivyakti – The City Arts Project by Torrent Group's UNM Foundation**. The reference is intended to guide Eventra's overall functionality and user experience, particularly event discovery, schedules, advance booking, digital passes, and event-day operations. Eventra will maintain its own identity, interface, and defined project scope.

## **1.2 Core Goal**

The primary goal of Eventra is to create a centralized platform where:

* Attendees can discover events and book tickets conveniently.  
* Organizers can publish events and manage registrations.  
* Digital QR tickets can be used for efficient entry verification.  
* Attendance can be recorded through a centralized verification system.  
* Administrators can monitor users, events, and platform activity.

The platform should provide a simple, consistent experience for all three user roles.

## **1.3 Problem Statement**

Event information and registration processes are often distributed across different platforms, social media pages, forms, and manual systems.

This can create problems such as:

* Difficulty finding relevant upcoming events.  
* Lack of centralized event information.  
* Manual registration and ticket management.  
* Difficulty tracking registrations and available tickets.  
* Time-consuming entry verification.  
* Possibility of duplicate or invalid ticket usage.  
* Lack of a centralized management interface for organizers.

Eventra addresses these problems by bringing the major stages of event discovery, booking, ticket generation, and attendance verification into one web application.

## **1.4 Target Environment**

**Initial Release:**

The initial version will be optimized for intra-college campus events, including:

* Technical events  
* Cultural events  
* Sports events  
* Workshops and seminars  
* Competitions  
* Other college-related activities

**Future Possibility:**

The platform can eventually be expanded into a multi-tenant event ecosystem supporting multiple colleges, institutions, organizations, and inter-university events.

Multi-tenant infrastructure is not part of the current V1 implementation.

## **1.5 Core User Journeys**

### **Attendee Journey**

1. Visit Eventra.  
2. Explore published events.  
3. Search or filter events.  
4. Open an event's details page.  
5. Select an available ticket category.  
6. Complete free registration or paid checkout.  
7. Receive booking confirmation.  
8. Access the digital ticket with its unique QR code.  
9. Present the QR code at the event venue.  
10. Get the ticket verified and attendance recorded.

### **Organizer Journey**

1. Register and access the organizer account.  
2. Open the organizer dashboard.  
3. Create a new event.  
4. Add event information, venue, date, time, capacity, and description.  
5. Configure ticket categories and pricing.  
6. Publish the event.  
7. Monitor registrations and ticket sales.  
8. Access attendee and booking information.  
9. Verify tickets at the venue using the QR scanner.  
10. Monitor attendance records.

### **Administrator Journey**

1. Log in through the administrator account.  
2. Access the admin dashboard.  
3. View platform activity.  
4. Manage registered users.  
5. Review submitted events.  
6. Approve or reject events.  
7. Monitor event and user activity.

## **1.6 Technology Stack**

The intended technology stack is:

| Layer | Technology |
| ----- | ----- |
| Backend | Python, Django |
| Frontend | HTML5, CSS3, JavaScript |
| Database | PostgreSQL |
| Image Processing | Pillow |
| QR Generation | Python QR Code Library |
| QR Scanning | Browser-based JavaScript QR scanner |
| Payment Gateway | Stripe API (Test Mode) |
| Authentication | Django Authentication and Sessions |
| Development | Git and GitHub |

**Important:** The implementation should follow this agreed stack. Do not introduce React, Tailwind CSS, JWT authentication, Razorpay, microservices, or additional frameworks unless explicitly approved.

---

# **2\. User Roles & Permissions**

Eventra will have three primary user roles:

1. Attendee  
2. Organizer  
3. Administrator

Each role will have a separate dashboard or interface with permissions based on its responsibilities.

## **2.1 Attendee**

An attendee is a user who visits Eventra to discover events and book tickets.

### **Permissions and Features**

**Account Management**

* Register a new account.  
* Log in and log out.  
* Manage basic profile information.  
* Access personal account information.

**Event Discovery**

* View published events.  
* Browse upcoming events.  
* Search events by name or relevant keywords.  
* Filter events by category.  
* Open individual event detail pages.  
* View event date, time, venue, description, and ticket availability.

**Ticket Booking**

* Select a ticket category.  
* View ticket prices and availability.  
* Book free tickets.  
* Complete paid bookings through Stripe Test Mode.  
* View booking confirmation after successful registration or payment.

**My Tickets**

* View previously booked tickets.  
* Access digital tickets.  
* View booking information and unique booking identifiers.  
* Display the QR code associated with a confirmed ticket.

**Restrictions**

* Cannot create or publish events.  
* Cannot modify another user's bookings.  
* Cannot access organizer or administrator dashboards.  
* Cannot modify ticket verification records.

## **2.2 Organizer**

An organizer is an authorized user who creates and manages events through Eventra.

Organizers can represent clubs, societies, institutions, organizations, or other event-hosting groups.

### **Permissions and Features**

**Organizer Account**

* Access the organizer dashboard.  
* Manage organizer profile information.  
* View organization details.

**Event Management**

* Create new events.  
* Edit existing events.  
* Manage event descriptions and images.  
* Add event category, venue, date, and time.  
* Set event capacity.  
* Manage event publication status.  
* View and manage their own events.

**Ticket Management**

* Create multiple ticket categories.  
* Set ticket names such as Early Bird, General, and VIP.  
* Configure ticket prices.  
* Set ticket quantities.  
* Monitor ticket availability and sales.

**Registration Management**

* View event registrations.  
* Access booking information.  
* View attendee details associated with their events.  
* Monitor registration counts and ticket sales.

**Event-Day Operations**

* Open the QR ticket scanner.  
* Select the event being managed.  
* Scan attendee QR codes.  
* Verify ticket validity.  
* Check whether a ticket has already been used.  
* Record successful check-ins.  
* Search for a booking using its Booking ID when QR scanning is unavailable.

**Restrictions**

* Can manage only their own events.  
* Cannot modify another organizer's events.  
* Cannot access platform-wide administrative controls.  
* Cannot manually bypass server-side ticket verification.

## **2.3 Administrator**

The administrator is responsible for managing and monitoring the Eventra platform.

### **Permissions and Features**

**Admin Dashboard**

* Access the administrator dashboard.  
* View overall platform information.  
* Monitor registered users and published events.  
* View relevant platform activity.

**User Management**

* View registered users.  
* Access user information.  
* Manage user accounts.  
* Monitor user roles.

**Event Moderation**

* View submitted events.  
* Review event information.  
* Approve events.  
* Reject events.  
* Monitor event publication status.

**Activity Monitoring**

* View relevant platform activity logs.  
* Monitor important administrative actions.  
* Maintain basic platform oversight.

**Restrictions**

* Administrative functions should be available only to authorized administrators.  
* Regular attendees and organizers must not access administrative controls.

## **2.4 Role-Based Access Control**

The application must enforce permissions on the server side, not only by hiding buttons or dashboard links.

| Functionality | Attendee | Organizer | Administrator |
| ----- | ----- | ----- | ----- |
| Register/Login | Yes | Yes | Authorized account |
| Browse Events | Yes | Yes | Yes |
| Book Tickets | Yes | No | No |
| View My Tickets | Yes | No | No |
| Create Events | No | Yes | No |
| Manage Own Events | No | Yes | No |
| Manage Ticket Categories | No | Yes | No |
| View Event Registrations | No | Own Events | Platform Oversight |
| Scan QR Tickets | No | Yes | Administrative Access if required |
| Record Attendance | No | Yes | Administrative Access if required |
| Manage Users | No | No | Yes |
| Approve/Reject Events | No | No | Yes |
| View Activity Logs | No | No | Yes |

---

# **3\. MVP Feature Specifications**

The following features define the Minimum Viable Product (V1) of Eventra.

Features should be implemented in a modular and maintainable manner. Each module must work with the relevant user permissions and database records.

## **3.1 Authentication & User Management**

**Purpose:** Provide secure account registration, login, and role-based access.

**Functional Requirements:**

* User registration with required information.  
* Login and logout functionality.  
* Password hashing using Django's authentication system.  
* Role assignment and role-based permissions.  
* Session-based authentication.  
* Basic profile management.  
* Protected routes and dashboards.

**Expected Result:** Users can securely access the features assigned to their roles.

## **3.2 Event Discovery & Homepage**

**Purpose:** Help attendees discover upcoming events through a centralized interface.

**Functional Requirements:**

* Display published events on the homepage.  
* Show featured or upcoming events.  
* Display event cards containing relevant information.  
* Search events by title or keywords.  
* Filter events by category.  
* Display event images, dates, venues, and relevant ticket information.  
* Provide navigation to individual event detail pages.

**Expected Result:** Attendees can quickly explore available events and find relevant information.

## **3.3 Event Details & Scheduling**

**Purpose:** Provide complete information about an individual event.

**Functional Requirements:**

* Display event title and banner image.  
* Display event description.  
* Display organizer information.  
* Display venue and event date.  
* Display start and end times.  
* Display available ticket categories.  
* Display ticket prices and availability.  
* Clearly communicate event status.  
* Provide a booking action for eligible events.

**Expected Result:** Attendees can understand the event and its available booking options before registering.

## **3.4 Organizer & Event Management**

**Purpose:** Allow organizers to create and manage their events.

**Functional Requirements:**

* Organizer dashboard.  
* Create new events.  
* Edit existing events.  
* Manage event descriptions and images.  
* Configure venue, date, and time.  
* Set event capacity.  
* Manage event status.  
* View events created by the logged-in organizer.  
* Submit events for administrator moderation where applicable.

**Expected Result:** Organizers can manage their own events without requiring administrator intervention for routine updates.

## **3.5 Ticket Category Management**

**Purpose:** Allow organizers to configure different ticket types for an event.

**Functional Requirements:**

* Create multiple ticket categories.  
* Set ticket category names.  
* Configure ticket prices.  
* Set available ticket quantities.  
* Display ticket availability to attendees.  
* Track ticket sales against available quantities.  
* Prevent bookings beyond the available quantity.

**Example Ticket Categories:**

* Early Bird  
* General  
* VIP

These are examples, not mandatory predefined categories.

**Expected Result:** Organizers can offer different ticket options and attendees can select from the available categories.

## **3.6 Booking & Registration Management**

**Purpose:** Handle attendee registration and ticket booking.

**Functional Requirements:**

* Allow attendees to select a ticket category.  
* Support free ticket registration.  
* Support paid ticket booking through Stripe Test Mode.  
* Generate a unique booking identifier.  
* Store booking details.  
* Display booking confirmation.  
* Maintain booking history.  
* Prevent booking beyond available ticket quantities.  
* Prevent duplicate or inconsistent booking records.

**Booking Statuses:**

* Pending  
* Confirmed  
* Failed  
* Cancelled, if cancellation is supported in the implemented workflow

**Expected Result:** Attendees can complete registrations and access their confirmed bookings.

## **3.7 Payment Integration**

**Purpose:** Enable paid ticket bookings through a test payment gateway.

**Functional Requirements:**

* Integrate Stripe API in Test Mode.  
* Create payment sessions through the backend.  
* Redirect users to the payment checkout flow.  
* Verify payment status on the server.  
* Use Stripe webhooks where required for reliable payment confirmation.  
* Update booking status only after successful payment verification.  
* Handle failed or incomplete payments.  
* Avoid generating confirmed paid tickets before payment verification.

**Important:** Only Stripe Test Mode is included in V1. Production payment processing, organizer payouts, commissions, and multiple payment gateways are excluded.

**Expected Result:** Paid bookings can be demonstrated and tested without processing real payments.

## **3.8 Digital Ticket & QR Code Generation**

**Purpose:** Provide attendees with digital tickets that can be verified at the event venue.

**Functional Requirements:**

* Generate a unique ticket record for a confirmed booking.  
* Generate a unique QR code for the ticket.  
* Display the QR code on the attendee's ticket page.  
* Display booking ID and relevant event information.  
* Provide a digital ticket view suitable for presentation at the venue.  
* Ensure the QR code represents a securely verifiable ticket identifier.

**Expected Result:** Attendees can access their digital tickets and present them for entry verification.

## **3.9 QR Scanner & Ticket Verification**

**Purpose:** Enable organizers to verify digital tickets and record attendance.

**Functional Requirements:**

* Provide a browser-based QR scanning interface.  
* Allow the organizer to select the relevant event.  
* Scan the QR code presented by an attendee.  
* Send the scanned identifier to the backend for verification.  
* Verify that the ticket exists.  
* Verify that the ticket belongs to the selected event.  
* Verify that the booking is confirmed.  
* Check whether the ticket has already been used.  
* Record successful check-in.  
* Provide clear verification feedback.

**Verification Results:**

1. **Valid:** Ticket is confirmed and unused. Record attendance and mark it as used.  
2. **Invalid:** Ticket does not exist, is not confirmed, or does not belong to the selected event.  
3. **Already Used:** Ticket has already been checked in. Prevent another successful check-in.

**Additional Functionality:**

* Manual Booking ID lookup as an alternative to QR scanning.  
* Display basic attendance information.  
* Display the number of checked-in attendees.

**Expected Result:** Organizers can verify tickets efficiently and prevent duplicate entry using the same ticket.

## **3.10 Organizer Dashboard**

**Purpose:** Give organizers a centralized view of their event activities.

**Functional Requirements:**

* Display total events created.  
* Display relevant registration information.  
* Display ticket sales information.  
* Display event status.  
* Provide access to event management.  
* Provide access to ticket management.  
* Provide access to attendee registrations.  
* Provide access to QR scanning and attendance records.

**Expected Result:** Organizers can monitor and manage their events from one dashboard.

## **3.11 Administrator Dashboard**

**Purpose:** Give administrators basic control over the platform.

**Functional Requirements:**

* Display platform-level overview information.  
* Display registered user information.  
* Display event information.  
* Provide user management controls.  
* Provide event moderation controls.  
* Allow event approval or rejection.  
* Display relevant activity logs.

**Expected Result:** Administrators can monitor platform activity and manage users and event submissions.

## **3.12 User Interface & Experience Requirements**

Eventra should follow a modern, engaging, and responsive event-marketplace design.

**Selected Design Direction:** Vibrant Event Marketplace.

### **Brand Identity**

| Element | Specification |
| ----- | ----- |
| Deep Indigo | `#241B52` |
| Primary Violet | `#5940D8` |
| Coral Accent | `#FF6B61` |
| Off-White Background | `#FAF9FC` |
| Charcoal Text | `#252436` |
| Muted Gray | `#777487` |
| White | `#FFFFFF` |

### **Typography**

* Headings: Poppins  
* Body Text: Inter  
* Buttons and Labels: Inter

### **Design Principles**

* Clean and modern interface.  
* Consistent navigation across the platform.  
* Clear visual hierarchy.  
* Attractive event cards and banners.  
* Easy-to-understand booking process.  
* Responsive layouts for desktop, tablet, and mobile.  
* Consistent buttons, forms, spacing, and typography.  
* Clear success, error, loading, and empty states.  
* Separate dashboards for attendees, organizers, and administrators.

### **Main Interface Areas**

**Public and Attendee Interface**

* Homepage  
* Event discovery  
* Search and filters  
* Event details  
* Booking and checkout  
* Booking confirmation  
* My Tickets  
* Digital QR ticket

**Organizer Interface**

* Organizer dashboard  
* Event listing and management  
* Create/Edit Event  
* Ticket category management  
* Registrations and attendee details  
* QR scanner  
* Attendance records

**Administrator Interface**

* Admin dashboard  
* User management  
* Event moderation  
* Activity logs

## **3.13 Non-Functional Requirements**

### **Security**

* Use Django's authentication and password hashing.  
* Enforce role-based authorization on the backend.  
* Protect sensitive routes and operations.  
* Validate user inputs on the server.  
* Verify payment status on the server.  
* Prevent duplicate ticket check-ins.  
* Protect against unauthorized access to other organizers' data.

### **Performance**

* Load event listings and details efficiently.  
* Avoid unnecessary database queries.  
* Optimize uploaded event images.  
* Keep dashboard operations responsive.

### **Reliability**

* Maintain consistent booking and payment records.  
* Prevent overbooking.  
* Ensure ticket verification uses server-side records.  
* Handle failed payments and invalid QR scans appropriately.

### **Usability**

* Provide clear navigation.  
* Use understandable messages and feedback.  
* Keep booking steps simple.  
* Make the QR verification interface easy to operate at an event venue.

### **Maintainability**

* Use Django's modular application structure.  
* Keep related functionality separated into logical modules.  
* Use reusable templates and shared UI components.  
* Maintain readable code and consistent naming conventions.

## **3.14 Core Data Requirements**

The current conceptual ER diagram identifies four core entities:

1. USER  
2. ORGANIZER  
3. EVENT  
4. TICKET\_TYPE

However, the complete functionality described in this PRD also requires the application to store booking, payment, ticket, and attendance information.

Therefore, the implementation database must account for these additional records. The original four-entity ER diagram should not be treated as the complete database schema.

The detailed database design should be finalized before implementation of the booking and ticketing modules.

At a minimum, the data model must support:

* User and role information.  
* Organizer profiles.  
* Event information.  
* Ticket categories and availability.  
* Booking records and booking status.  
* Payment references and payment status.  
* Unique digital ticket identifiers.  
* QR ticket verification.  
* Attendance and check-in records.

The final database relationships, constraints, and field definitions should be documented in the database design phase.

---

# **4\. Out of Scope for V1**

The following features are not part of the current Eventra MVP. They may be considered for future versions, but should not be implemented without explicit approval.

## **4.1 Advanced Multi-Organization Infrastructure**

* Full multi-tenant architecture.  
* Dedicated organization workspaces with isolated infrastructure.  
* Multi-college event network.  
* Inter-university event discovery and management.

## **4.2 Social & Community Features**

* User-to-user messaging.  
* Public social feeds.  
* Comments and discussions.  
* Following organizers or attendees.  
* Community forums.  
* Social networking functionality.

## **4.3 AI-Based Features**

* AI event recommendations.  
* Personalized event discovery.  
* Predictive attendee analytics.  
* AI-powered organizer assistance.

## **4.4 Advanced Ticketing Features**

* Interactive seat maps.  
* Seat-level reservation.  
* Automatic seat allocation.  
* Multiple production payment gateways.  
* Organizer payouts and commissions.  
* Subscription-based ticketing.  
* Production refunds and payment settlement workflows.

## **4.5 Marketing & Communication Automation**

* SMS notifications.  
* Push notifications.  
* Automated marketing campaigns.  
* Referral systems.  
* Coupon and promotional code systems.  
* Advanced reminder automation.

## **4.6 Advanced Event Operations**

* Dedicated volunteer operations application.  
* Advanced crowd management.  
* Real-time venue capacity monitoring.  
* Complex guest-entry management.  
* Multi-stage access permissions.  
* Advanced operational analytics.

## **4.7 Platform & Infrastructure**

* Native Android application.  
* Native iOS application.  
* Microservices architecture.  
* Complex third-party service integrations.  
* Enterprise-level analytics infrastructure.

---

# **Final Product Definition**

Eventra V1 is a Django-based event discovery and management web application that connects attendees, organizers, and administrators through a centralized platform.

Its main functionality covers:

1. User authentication and role-based access.  
2. Event discovery and information.  
3. Organizer event management.  
4. Ticket category management.  
5. Free and paid ticket booking.  
6. Stripe Test Mode payment integration.  
7. Digital ticket and QR code generation.  
8. QR-based ticket verification.  
9. Attendance tracking.  
10. Organizer and administrator dashboards.

The primary objective is to deliver a working end-to-end event experience:

**Discover → Explore → Book → Confirm → Receive QR Ticket → Verify Entry → Record Attendance**

All V1 development should prioritize completing this journey reliably before considering additional features or advanced integrations.

**Important implementation note:** The original ER diagram contains only `USER`, `ORGANIZER`, `EVENT`, and `TICKET_TYPE`. The PRD now explicitly identifies the additional booking, payment, ticket, and attendance data requirements so the coding assistant doesn't build an incomplete database around the four-entity diagram.

This version can serve as the main product reference for your development phases and AI coding assistant.

