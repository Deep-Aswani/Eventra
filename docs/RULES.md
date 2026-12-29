

````
# RULES.md
# Eventra — AI Coding Guardrails

These rules are mandatory for every AI coding assistant working on Eventra.

They define how code must be written, how the architecture must be maintained, how sensitive operations must be handled, and what the AI is allowed or not allowed to change.

When instructions conflict, follow this priority:

1. Explicit instructions from the project owner.
2. Approved product scope in `PRD.md`.
3. Technical decisions in `TRD.md`.
4. Database definitions in `SCHEMA.md`.
5. Application flows in `FLOW.md`.
6. UI/UX specifications in `DESIGN.md`.
7. These coding guardrails.

Never silently override an approved project decision.

---

# 1. General Development Rules

## 1.1 Understand Before Implementing

Before making changes:

- Read the relevant sections of the project documentation.
- Understand the existing folder structure.
- Inspect related models, views, templates, forms, URLs, and services.
- Check how the existing feature is implemented.
- Identify dependencies between the requested change and other modules.
- Reuse existing functionality wherever possible.

Do not start implementing a feature based only on its name or a short description.

## 1.2 Preserve Existing Functionality

- Do not break existing working features while implementing new ones.
- Do not unnecessarily rewrite existing files.
- Do not replace working implementations without a clear reason.
- Do not remove existing functionality unless explicitly requested.
- Keep changes limited to the requested feature.
- Check related modules before modifying shared code.

## 1.3 No Assumptions About Requirements

If a requirement is unclear:

- Inspect the project documentation and existing implementation first.
- Follow an already documented decision when one exists.
- If the missing detail affects architecture, database structure, security, or product behavior, ask for clarification.
- Do not invent business rules.
- Do not implement additional functionality just because it seems useful.

---

# 2. Code Style and Architecture

## 2.1 Approved Technology Stack

Use only the approved Eventra technology stack.

| Area | Approved Technology |
|---|---|
| Backend | Python |
| Web Framework | Django |
| Database | PostgreSQL |
| Frontend | HTML5, CSS3, JavaScript |
| UI Rendering | Django Templates |
| Image Handling | Pillow |
| QR Generation | Python `qrcode` |
| Payments | Stripe API in Test Mode |
| Authentication | Django Authentication and Sessions |

### Strict Restrictions

Do not introduce the following without explicit approval:

- React or Next.js.
- Vue or Angular.
- Tailwind CSS.
- Django REST Framework.
- JWT authentication.
- Microservices.
- Redis or Celery.
- Razorpay or another payment provider.
- External notification services.
- Additional databases.
- Unapproved UI frameworks.
- Unapproved state-management libraries.

Do not replace an approved technology simply because another tool appears easier or more modern.

## 2.2 Code Organization

Follow the existing project structure documented in `TRD.md`.

General rules:

- Keep Django applications separated by responsibility.
- Keep database models inside their appropriate Django apps.
- Keep request handling in views.
- Keep URL patterns inside the appropriate URL configuration.
- Keep reusable business logic in dedicated service modules.
- Keep forms and validation logic organized.
- Keep templates grouped by application and page purpose.
- Keep static CSS, JavaScript, and images inside the established static directory.
- Keep uploaded media separate from static assets.
- Keep shared reusable templates and components in their designated locations.

Do not create a new folder hierarchy when an appropriate location already exists.

Do not reorganize the entire project without approval.

## 2.3 Modular Code

Every module should have a clear responsibility.

Follow these principles:

- Avoid unnecessarily large files.
- Avoid placing unrelated business logic inside one view.
- Extract repeated logic into reusable functions or services.
- Keep database operations separate from presentation logic where practical.
- Reuse shared templates and UI components.
- Avoid unnecessary duplication.
- Avoid deeply nested conditional logic.
- Use meaningful function, class, variable, and file names.

A function should perform one clear task whenever practical.

Do not create abstractions that make simple code unnecessarily complicated.

## 2.4 Python Code Style

Follow clean and consistent Python conventions.

Mandatory rules:

- Use meaningful `snake_case` names for functions and variables.
- Use `PascalCase` for classes.
- Use uppercase names for constants.
- Follow PEP 8.
- Add type hints to function parameters and return values.
- Use docstrings for important classes and complex functions.
- Avoid unexplained magic numbers and hardcoded values.
- Use Django's ORM for database operations.
- Handle expected exceptions explicitly.
- Avoid broad exception handling unless there is a clear recovery strategy.

Example:

```python
def calculate_booking_total(
    unit_price: Decimal,
    quantity: int
) -> Decimal:
    return unit_price * quantity
````

Use `Decimal` for monetary calculations.

Do not use floating-point arithmetic for payment amounts.

## **2.5 Strict Typing**

Use type hints consistently in Python code.

Rules:

* Annotate function parameters.  
* Annotate return types.  
* Use appropriate Django model and form types where practical.  
* Use `Optional` or union types when a value may be missing.  
* Avoid using `Any` unless genuinely necessary.  
* Avoid silently converting values between incompatible types.  
* Validate external input before using it.

For JavaScript:

* Use clear variable names.  
* Prefer `const` when reassignment is unnecessary.  
* Use `let` only when reassignment is required.  
* Avoid unnecessary global variables.  
* Use predictable function interfaces.  
* Validate values received from server responses.  
* Avoid unsafe DOM manipulation.

Do not introduce TypeScript or additional typing infrastructure without approval.

## **2.6 Django Architecture**

Follow Django's established request-response architecture.

Expected responsibilities:

**Models**

* Define database structure and model-level behavior.  
* Use appropriate relationships and constraints.  
* Keep data integrity rules close to the relevant data where practical.

**Views**

* Handle incoming requests.  
* Apply authentication and permission checks.  
* Coordinate forms, services, and database operations.  
* Return appropriate responses.

**Forms**

* Validate user-submitted form data.  
* Provide clear validation errors.  
* Never replace important server-side business validation with browser-only validation.

**Services**

* Handle reusable business operations.  
* Keep payment, booking, inventory, and ticket-verification logic organized.  
* Use database transactions where necessary.

**Templates**

* Render server-provided data.  
* Keep presentation logic simple.  
* Reuse common layouts and partials.  
* Do not expose secrets or internal implementation details.

**URLs**

* Keep routes organized and named.  
* Use Django URL names for internal navigation where practical.

Do not move business-critical logic into templates or browser-side JavaScript.

## **2.7 Server vs. Client Boundaries**

The server is the source of truth for all important business operations.

### **Server-Side Responsibilities**

The Django backend must control:

* Authentication.  
* Authorization and role permissions.  
* Event ownership.  
* Event moderation.  
* Ticket category availability.  
* Booking creation.  
* Booking status changes.  
* Price calculations.  
* Inventory reservations and releases.  
* Payment verification.  
* QR ticket generation.  
* QR ticket validation.  
* Attendance and check-in records.  
* Administrative actions.

### **Client-Side Responsibilities**

HTML, CSS, and JavaScript may handle:

* Interactive menus.  
* Form interactions.  
* Search input.  
* Category filter controls.  
* Quantity selectors.  
* Modal interactions.  
* Camera access for QR scanning.  
* Client-side validation for immediate feedback.  
* Loading indicators.  
* Displaying server responses.

### **Mandatory Boundary Rules**

* Never trust client-submitted prices.  
* Never trust client-submitted payment status.  
* Never trust client-submitted ticket availability.  
* Never trust client-submitted user roles.  
* Never trust client-submitted organizer ownership.  
* Never allow JavaScript to independently confirm a booking.  
* Never allow a frontend QR scan to approve entry without backend verification.

Client-side validation improves usability but does not replace server-side validation.

# **3\. Database and Data Integrity Rules**

## **3.1 Database Changes**

`SCHEMA.md` is the reference for the approved database structure.

Before changing a model:

1. Inspect the existing model.  
2. Check its documented structure in `SCHEMA.md`.  
3. Identify affected relationships and dependent features.  
4. Determine whether a migration is required.  
5. Update the documentation when a schema change is approved.

### **Strict Rules**

* Never silently add a database model.  
* Never silently add or remove a field.  
* Never change field types without approval.  
* Never change relationships without approval.  
* Never rename database fields without checking dependencies.  
* Never remove existing data through an unapproved migration.  
* Never create duplicate models for an existing responsibility.  
* Never modify the database manually to bypass Django migrations.

If a schema change is necessary:

1. Explain why the change is required.  
2. Identify affected models and relationships.  
3. Explain its impact on existing features.  
4. Request approval when the change affects the agreed design.  
5. Update `SCHEMA.md`.  
6. Create the appropriate Django migration.  
7. Verify that related functionality still works.

Documentation and implementation must remain synchronized.

## **3.2 Database Operations**

* Use Django ORM for database access.  
* Use database constraints where appropriate.  
* Use foreign keys and appropriate relationship definitions.  
* Avoid raw SQL unless there is a justified technical requirement.  
* Never build SQL queries by concatenating untrusted input.  
* Use transactions for operations involving multiple related records.  
* Avoid unnecessary database queries.  
* Use `select_related()` and `prefetch_related()` when appropriate.  
* Avoid N+1 query problems.

## **3.3 Data Integrity**

The backend must prevent:

* Duplicate confirmed bookings where not permitted.  
* Negative ticket quantities.  
* Inventory exceeding configured capacity.  
* Invalid booking-to-event relationships.  
* Unauthorized organizer access to another organizer's data.  
* Duplicate check-in records.  
* Invalid payment-to-booking relationships.  
* Invalid ticket state transitions.

Do not rely on frontend restrictions to protect database integrity.

# **4\. Data and Payment Security**

This section contains mandatory security requirements.

## **4.1 Authentication**

Use Django's built-in authentication and session system.

Rules:

* Never store plaintext passwords.  
* Never manually implement password hashing when Django provides the required functionality.  
* Use Django authentication APIs.  
* Protect authenticated routes.  
* Enforce role-based access.  
* Validate permissions on the backend.  
* Use secure session handling.  
* Protect sensitive account actions.

Never assume that hiding a button or page in the frontend provides authorization.

## **4.2 Role-Based Authorization**

Eventra has three primary roles:

1. Attendee.  
2. Organizer.  
3. Administrator.

Every protected operation must verify the user's permissions.

### **Attendee**

* Can manage their own account.  
* Can browse published events.  
* Can create and access their own bookings.  
* Can access their own digital tickets.  
* Cannot access organizer or administrator functionality.

### **Organizer**

* Can manage their own organizer profile.  
* Can create and manage permitted events.  
* Can manage ticket categories for their own events.  
* Can view registrations for their own events.  
* Can verify tickets for events they are authorized to manage.  
* Cannot access another organizer's private event data.

### **Administrator**

* Can access administrative functionality.  
* Can manage users according to approved permissions.  
* Can moderate submitted events.  
* Can access relevant activity logs.

Never trust a role value received from the browser.

## **4.3 CSRF and Request Security**

* Keep Django CSRF protection enabled.  
* Include CSRF tokens in applicable POST forms.  
* Protect state-changing requests.  
* Do not use GET requests for destructive operations.  
* Validate uploaded files.  
* Restrict file types and file sizes.  
* Escape untrusted content when rendering it.  
* Avoid unsafe HTML rendering.  
* Do not expose internal error traces to users.

Never disable security middleware to make a feature work.

## **4.4 Server-Side Price Validation**

This is mandatory for every booking.

The backend must calculate the final booking amount.

Rules:

* Receive the selected ticket category and quantity from the client.  
* Retrieve the actual ticket category from the database.  
* Retrieve the current price from the database.  
* Validate that the ticket category belongs to the requested event.  
* Validate that the category is active and available.  
* Validate the requested quantity.  
* Calculate the total using backend values.  
* Use `Decimal` for all monetary calculations.  
* Apply only approved pricing rules.  
* Store the calculated amount with the booking or payment record as specified by the schema.

Never accept the following as authoritative client input:

* Unit price.  
* Total price.  
* Discount amount.  
* Payment status.  
* Remaining inventory.  
* Booking confirmation status.

Even if the browser displays the correct amount, the backend must calculate it again.

## **4.5 Ticket Inventory Validation**

Eventra V1 uses ticket-category inventory.

It does not use individual seat inventory.

The backend must:

* Check available ticket quantity.  
* Validate the requested quantity.  
* Prevent negative inventory.  
* Prevent overbooking.  
* Recheck availability during booking creation.  
* Use a database transaction for inventory-sensitive operations.  
* Lock the relevant ticket inventory row when required.  
* Update reserved and available quantities consistently.  
* Release expired reservations correctly.  
* Prevent multiple requests from reserving the same inventory.

Use PostgreSQL transactions and appropriate row-level locking, such as Django's `select_for_update()`, where necessary.

### **Important Restrictions**

Do not implement:

* Seat-level inventory.  
* Seat maps.  
* Individual seat locking.  
* Seat availability states.  
* Seat assignment.

These are outside Eventra V1.

## **4.6 Temporary Inventory Reservations**

Paid bookings may require temporary inventory reservations.

Rules:

* Reserve inventory using a database transaction.  
* Store reservation expiry information.  
* Prevent expired reservations from consuming inventory permanently.  
* Release inventory when a reservation expires or is cancelled according to the approved flow.  
* Recheck availability before confirming a paid booking.  
* Prevent two concurrent requests from exceeding the ticket quantity.

A temporary reservation is not a confirmed booking.

Never generate a valid entry ticket merely because inventory was temporarily reserved.

## **4.7 Stripe Payment Security**

Eventra uses Stripe in Test Mode.

### **Mandatory Rules**

* Use Stripe's official server-side integration.  
* Create payment sessions or payment intents through the backend as defined by the approved implementation.  
* Calculate payment amounts on the server.  
* Associate payments with the correct booking.  
* Store payment references and statuses securely.  
* Never expose secret API keys to the frontend.  
* Never trust a browser redirect as proof of successful payment.  
* Never mark a booking as paid based only on a client-side response.

### **Payment Confirmation**

A paid booking must only be confirmed after the backend receives and verifies the appropriate Stripe payment confirmation.

The successful payment workflow must:

1. Receive the Stripe webhook.  
2. Verify its signature.  
3. Validate the event type.  
4. Identify the associated booking or payment.  
5. Confirm the payment status with the appropriate Stripe data.  
6. Prevent duplicate processing.  
7. Update the payment and booking records safely.  
8. Confirm ticket issuance only after successful verification.

### **Webhook Verification**

* Verify webhook signatures using the Stripe endpoint signing secret.  
* Use the original request body required for signature verification.  
* Reject invalid signatures.  
* Do not process unverified webhook events.  
* Handle repeated webhook deliveries safely.  
* Use event IDs or another approved idempotency mechanism to prevent duplicate processing.  
* Handle unexpected webhook event types safely.

Never bypass webhook verification during normal application execution.

### **Payment Failure and Expiry**

Handle these cases explicitly:

* Payment failed.  
* Payment cancelled.  
* Payment session expired.  
* Webhook delayed.  
* Webhook delivered multiple times.  
* Payment succeeded after the inventory reservation expired.  
* Booking no longer has sufficient available inventory.

Do not issue tickets when payment and inventory states cannot be safely reconciled.

If a late payment creates an unresolved inventory conflict, follow an explicitly approved recovery or refund process. Do not silently overbook.

## **4.8 Environment Variables and Secrets**

Sensitive values must never be hardcoded.

Use environment variables for:

* Django secret key.  
* Database credentials.  
* Stripe secret key.  
* Stripe publishable key where configuration requires it.  
* Stripe webhook signing secret.  
* Other sensitive configuration values.

Rules:

* Keep `.env` out of version control.  
* Add `.env` to `.gitignore`.  
* Provide a safe `.env.example` containing placeholder values only.  
* Never commit real credentials.  
* Never print secrets in logs.  
* Never expose secret keys in templates or JavaScript.  
* Never include credentials in error messages.  
* Never copy production secrets into documentation or source code.

If a required environment variable is missing, fail safely with a clear server-side configuration error.

Do not silently substitute fake credentials.

## **4.9 QR Code and Ticket Security**

* Generate ticket QR codes on the backend.  
* Use a unique and secure ticket identifier or token.  
* Do not encode sensitive personal information directly into the QR code.  
* Validate every scanned ticket through the backend.  
* Confirm that the ticket belongs to the correct event.  
* Confirm that the booking is eligible for entry.  
* Reject invalid, cancelled, or unconfirmed tickets.  
* Reject tickets that have already been used.  
* Record successful check-ins in the database.

### **Atomic Check-In**

Ticket verification and attendance updates must be atomic.

Use a transaction and appropriate row locking to prevent concurrent scans from approving the same ticket more than once.

A successful scan must update the ticket/check-in state only once.

Never treat a successful QR image decode as successful ticket validation.

# **5\. AI Behavior Constraints**

These rules control how the AI coding assistant makes decisions.

## **5.1 No Unapproved Packages**

Do not install, import, or introduce new dependencies without approval.

Before suggesting a package:

1. Check whether the required functionality already exists in Django or the approved stack.  
2. Check the current installed dependencies.  
3. Explain why the additional package is necessary.  
4. Identify its impact on the project.  
5. Request approval.

Never silently:

* Install a package.  
* Upgrade dependencies.  
* Replace an existing library.  
* Add a frontend framework.  
* Add an external service.  
* Change the package manager.

If a package is approved, update the appropriate dependency file.

## **5.2 No Silent Architecture Changes**

Never change the approved architecture without permission.

Examples of prohibited silent changes:

* Replacing Django templates with React.  
* Introducing a REST API architecture.  
* Replacing session authentication with JWT.  
* Splitting the project into microservices.  
* Changing the database.  
* Introducing a new payment gateway.  
* Moving business logic into the frontend.  
* Replacing the approved QR workflow.

If an architectural change appears necessary, explain the reason and wait for approval.

## **5.3 No Silent Schema Changes**

`SCHEMA.md` must always reflect the actual approved database structure.

Whenever an approved schema change is required:

1. Explain the proposed change.  
2. Identify the affected models and fields.  
3. Explain why it is needed.  
4. Identify affected features and relationships.  
5. Update `SCHEMA.md`.  
6. Create the required migration.  
7. Test the affected functionality.

Never update Django models while leaving the database documentation outdated.

Never create migrations that make undocumented or unexplained changes.

## **5.4 No Unapproved Features**

Implement only features that belong to the approved Eventra scope.

Do not independently add:

* Seat selection.  
* Seat locking.  
* Companion/showmate functionality.  
* Matchmaking.  
* Social networking.  
* Guest management.  
* Advanced crowd management.  
* Multi-venue operations.  
* External notification systems.  
* Advanced analytics beyond the approved requirements.  
* Multi-college networking.  
* Any other unapproved future feature.

If an idea could improve Eventra but is outside V1, mention it as a future suggestion rather than implementing it.

## **5.5 No Fake or Hardcoded Application Data**

Do not use fake data to make a working application appear complete.

Avoid hardcoding:

* Dashboard statistics.  
* Revenue.  
* Ticket sales.  
* Event counts.  
* Attendee records.  
* Booking statuses.  
* Ticket availability.  
* Payment results.  
* Check-in counts.

Use actual backend data.

For development and testing, use clearly identified fixtures or test data.

Never mix sample data with real application records.

## **5.6 Always Handle UI States**

Every data-driven page and interactive component must account for:

1. Loading.  
2. Success.  
3. Empty.  
4. Error.  
5. Disabled or unavailable, where applicable.

Examples:

### **Event Listings**

* Loading: show skeleton cards or a suitable loading indicator.  
* Success: display available events.  
* Empty: explain that no events are available.  
* Error: show a clear message and retry option.

### **Booking**

* Loading: disable repeated submission and show progress.  
* Success: display booking confirmation.  
* Error: explain the failure and preserve useful form information.  
* Unavailable: prevent booking when inventory is insufficient.

### **Payments**

* Processing: show a clear processing state.  
* Success: show confirmation only after verified payment.  
* Failed: show a clear failure state.  
* Pending: do not display a confirmed ticket prematurely.

### **QR Verification**

* Scanning: indicate camera and scanning status.  
* Valid: display successful verification.  
* Invalid: display rejection.  
* Already Used: display the duplicate check-in warning.  
* Error: provide a useful recovery option.

Never leave users with a blank page or unexplained failure.

## **5.7 No Placeholder Implementations**

Do not present incomplete functionality as finished.

Prohibited examples:

* Buttons without working actions.  
* Forms that do not save data.  
* Fake payment success.  
* QR scanning that does not validate tickets.  
* Dashboard metrics containing hardcoded values.  
* Navigation links pointing to unrelated pages.  
* Placeholder pages presented as complete features.

If a feature cannot be completed within the current task, clearly explain what remains incomplete.

## **5.8 No Unnecessary Refactoring**

* Do not rewrite unrelated modules.  
* Do not rename files without a reason.  
* Do not change shared interfaces unnecessarily.  
* Do not remove working code to simplify a task.  
* Do not modify unrelated styles or templates.  
* Do not introduce new abstractions without a practical benefit.

Keep each implementation focused on the requested objective.

## **5.9 No Documentation Drift**

Whenever an approved change affects project behavior, update the relevant documentation.

| Change | Documentation to Check |
| ----- | ----- |
| Product feature or scope | PRD.md |
| Architecture or dependencies | TRD.md |
| Database model or relationship | SCHEMA.md |
| User journey or route | FLOW.md |
| Visual design or component behavior | DESIGN.md |
| Coding conventions or development rules | RULES.md |

Do not update unrelated documents unnecessarily.

Documentation must describe the actual implemented and approved system.

# **6\. Testing and Quality Assurance**

## **6.1 Testing Requirements**

Every important feature must be tested before being considered complete.

Use Django's testing facilities and the existing project testing setup.

Test relevant cases such as:

* Valid user authentication.  
* Invalid login attempts.  
* Role-based access restrictions.  
* Event creation and editing.  
* Event moderation.  
* Ticket availability.  
* Booking creation.  
* Duplicate booking requests.  
* Concurrent inventory reservations.  
* Payment success and failure.  
* Invalid webhook signatures.  
* Duplicate webhook delivery.  
* QR ticket validation.  
* Invalid QR codes.  
* Already-used tickets.  
* Wrong-event tickets.  
* Duplicate check-in attempts.

## **6.2 Regression Testing**

After implementing a feature:

* Test the new functionality.  
* Test related existing functionality.  
* Check affected navigation.  
* Check database changes.  
* Check role permissions.  
* Check responsive behavior.  
* Check error handling.

Do not assume that a successful page load means the feature is working correctly.

## **6.3 Code Quality**

Before completing a task:

* Check for syntax errors.  
* Check imports.  
* Check model relationships.  
* Check URL names and references.  
* Check template rendering.  
* Check form validation.  
* Check permission handling.  
* Check database migrations.  
* Check for accidental hardcoded values.  
* Check for exposed credentials.  
* Check relevant tests.

Do not claim tests passed unless they were actually executed successfully.

# **7\. Git and File Management Rules**

## **7.1 Git Safety**

* Follow the existing branch and commit workflow.  
* Do not overwrite unrelated changes.  
* Do not delete uncommitted user work.  
* Do not force-push.  
* Do not reset or clean the repository without explicit approval.  
* Do not commit `.env` files or secrets.  
* Keep changes focused and reviewable.

## **7.2 File Modification**

Before modifying an existing file:

* Inspect its current contents.  
* Understand its dependencies.  
* Preserve existing working logic.  
* Avoid replacing the entire file unnecessarily.

Before deleting a file:

* Check whether it is referenced elsewhere.  
* Explain why deletion is necessary.  
* Obtain approval if the deletion affects existing functionality.

# **8\. AI Execution Workflow**

For every development task, follow this workflow.

## **Step 1: Understand**

* Read the task carefully.  
* Inspect relevant documentation.  
* Inspect the existing implementation.  
* Identify dependencies and constraints.

## **Step 2: Plan**

* Identify the files that need modification.  
* Identify backend, frontend, and database changes.  
* Identify security and permission requirements.  
* Identify required tests.  
* Identify any documentation updates.

For significant tasks, present a short implementation plan before making changes.

## **Step 3: Implement**

* Follow the approved architecture.  
* Reuse existing components and services.  
* Keep code modular.  
* Validate all important data on the backend.  
* Implement the required UI states.  
* Avoid unrelated modifications.

## **Step 4: Test**

* Run relevant tests.  
* Verify the expected user journey.  
* Check important failure cases.  
* Check permissions and data integrity.  
* Fix issues introduced by the implementation.

## **Step 5: Review**

Check:

* Does the implementation match the requirement?  
* Does it follow the approved technology stack?  
* Does it preserve existing functionality?  
* Are database changes documented?  
* Are sensitive operations secure?  
* Are loading, empty, and error states handled?  
* Is the interface responsive?  
* Were any unapproved features or dependencies introduced?

## **Step 6: Report**

After completing the task, provide a concise report containing:

1. What was implemented.  
2. Which files were created or modified.  
3. Important implementation decisions.  
4. Tests executed and their results.  
5. Any remaining limitations or incomplete work.  
6. Any documentation that was updated.

Do not claim completion if important parts remain unfinished.

# **9\. Critical Eventra V1 Restrictions**

These restrictions must never be ignored.

| Area | Mandatory Rule |
| ----- | ----- |
| Backend | Django |
| Database | PostgreSQL |
| Frontend | Django Templates, HTML, CSS, JavaScript |
| Authentication | Django sessions |
| Payments | Stripe Test Mode |
| QR Generation | Python `qrcode` |
| Image Processing | Pillow |
| Inventory | Ticket-category inventory |
| Booking Validation | Server-side |
| Payment Confirmation | Verified Stripe webhook |
| QR Verification | Backend validation |
| Attendance | Atomic check-in |
| Architecture | Modular monolithic Django application |
| Documentation | Keep all project documents synchronized |

### **Explicitly Out of Scope**

Do not implement without approval:

* React or another frontend framework.  
* JWT authentication.  
* Seat-level booking.  
* Interactive seat maps.  
* Seat locking.  
* Companion/showmate profiles.  
* Matchmaking.  
* Multi-college networking.  
* Microservices.  
* Unapproved payment gateways.  
* Unapproved external notification services.

# **10\. Final Instruction**

You are working on an existing MCA capstone project, not creating an entirely new product based on your own assumptions.

Your responsibility is to implement the owner's approved requirements accurately, maintain the existing architecture, protect application data, and produce reliable working functionality.

Follow all six project documents:

* `PRD.md` — What Eventra must do.  
* `TRD.md` — How Eventra must be built.  
* `SCHEMA.md` — How Eventra stores and manages data.  
* `FLOW.md` — How users interact with Eventra.  
* `DESIGN.md` — How Eventra looks and behaves.  
* `RULES.md` — How you must write and modify the code.

**Golden Rules:**

1. Never invent requirements.  
2. Never introduce unapproved technologies.  
3. Never make silent database or architecture changes.  
4. Never trust client-side data for important business operations.  
5. Never expose secrets or compromise payment security.  
6. Never leave important UI states unhandled.  
7. Never break existing functionality unnecessarily.  
8. Always test your implementation.  
9. Always keep documentation synchronized.  
10. Ask before making decisions that change the approved project scope.

**Build what is approved. Keep it secure. Keep it maintainable. Do not overengineer.**