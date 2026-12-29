\# DESIGN.md

\# Eventra — UI/UX Design Brief

\*\*Product:\*\* Eventra  

\*\*Tagline:\*\* Discover. Book. Experience.  

\*\*Design Direction:\*\* Vibrant Event Marketplace  

\*\*Primary Reference:\*\* BookMyShow-inspired event discovery combined with a modern event-management dashboard.

\---

\# 1\. Design Philosophy

\#\# 1.1 Overall Design Direction

Eventra should feel like a modern, vibrant, and engaging event marketplace where users can easily discover events, book tickets, and manage their event experiences.

The interface should balance:

\- Vibrant visual elements that make events attractive.

\- Clean layouts that make information easy to understand.

\- Professional dashboards for organizers and administrators.

\- Simple navigation and predictable interactions.

\- Consistent branding across attendee, organizer, and admin interfaces.

The design should take inspiration from the provided Eventra reference images without copying them literally.

\#\# 1.2 Core Design Principles

1\. \*\*Visual Appeal:\*\* Use event banners, attractive imagery, gradients, and carefully placed accent colors.

2\. \*\*Clarity:\*\* Important information such as event dates, venues, ticket prices, and availability must be easy to find.

3\. \*\*Consistency:\*\* Reuse the same colors, typography, spacing, buttons, and component styles throughout the platform.

4\. \*\*Simplicity:\*\* Avoid unnecessary visual elements, complicated navigation, and excessive animations.

5\. \*\*Responsiveness:\*\* Every page must work properly on mobile, tablet, and desktop.

6\. \*\*Accessibility:\*\* Maintain readable text, sufficient contrast, visible focus states, and clear interaction feedback.

\---

\# 2\. Design System

\#\# 2.1 Color Palette

Eventra uses a vibrant indigo-and-coral identity.

\#\#\# Primary Brand Colors

\| Color \| Hex Code \| Usage \|

\|---\|---\|---\|

\| Deep Indigo \| \#241B52 \| Main navigation, dark headers, sidebar, footer \|

\| Primary Violet \| \#5940D8 \| Primary buttons, links, active states, highlights \|

\| Vibrant Coral \| \#FF6B61 \| Important CTAs, promotional highlights, secondary accents \|

\#\#\# Supporting Colors

\| Color \| Hex Code \| Usage \|

\|---\|---\|---\|

\| Off-White \| \#FAF9FC \| Main page background \|

\| White \| \#FFFFFF \| Cards, forms, panels, content surfaces \|

\| Charcoal \| \#252436 \| Main text and headings \|

\| Muted Gray \| \#777487 \| Secondary text, descriptions, metadata \|

\| Light Border \| \#E9E6F0 \| Card borders, dividers, input borders \|

\| Soft Violet \| \#F0ECFF \| Selected filters, subtle backgrounds, highlighted sections \|

\| Light Coral \| \#FFF0EE \| Coral-tinted backgrounds and promotional notices \|

\#\#\# Status Colors

\| Status \| Color \| Usage \|

\|---\|---\|---\|

\| Success \| \#16A36A \| Confirmed bookings, valid tickets, checked-in status \|

\| Warning \| \#E99A24 \| Pending actions, upcoming events, limited availability \|

\| Error \| \#E5484D \| Invalid tickets, failed payments, form errors \|

\| Information \| \#3478D4 \| Informational messages and neutral status indicators \|

\#\#\# Color Usage Rules

\- Deep Indigo should establish the platform's identity.

\- Primary Violet should be the main interactive color.

\- Coral should be used selectively for important actions and visual emphasis.

\- White and Off-White should provide clean content surfaces.

\- Avoid using all three brand colors equally in every component.

\- Status colors must communicate actual states and should not be used decoratively.

\- Maintain readable contrast between text and background colors.

\#\# 2.2 Dark and Light Mode Rules

\#\#\# Default Theme: Light Mode

Light mode is the primary design direction for Eventra V1.

Use:

\- Off-White for the main page background.

\- White for cards, forms, dashboards, and content panels.

\- Deep Indigo for navigation and selected dark surfaces.

\- Charcoal for headings and body text.

\- Muted Gray for secondary information.

\- Violet and Coral for interactive elements and highlights.

The provided reference images primarily follow this visual direction.

\#\#\# Dark Mode

Dark mode is not a required V1 feature.

If introduced in a future version:

\- Use Deep Indigo or a darker neutral surface as the primary background.

\- Use slightly lighter dark surfaces for cards and panels.

\- Use White or Off-White for primary text.

\- Use muted light-gray text for descriptions.

\- Retain Violet and Coral as brand accents.

\- Preserve the same component hierarchy and interaction states.

Do not create two separate design systems for light and dark mode. Both themes should use the same design tokens.

\#\# 2.3 Typography

Use two primary typefaces:

\| Font \| Usage \|

\|---\|---\|

\| Poppins \| Main headings, section titles, prominent labels \|

\| Inter \| Body text, forms, buttons, navigation, metadata \|

\#\#\# Typography Scale

\| Element \| Desktop Size \| Weight \|

\|---\|---:\|---\|

\| Main Hero Heading \| 40–48px \| 700 \|

\| Page Heading \| 28–32px \| 700 \|

\| Section Heading \| 20–24px \| 600–700 \|

\| Card Heading \| 16–18px \| 600 \|

\| Body Text \| 14–16px \| 400 \|

\| Supporting Text \| 12–14px \| 400 \|

\| Button Text \| 14–15px \| 600 \|

\| Small Labels \| 11–12px \| 500–600 \|

\#\#\# Typography Rules

\- Use Poppins for prominent headings and important visual statements.

\- Use Inter for most interface text.

\- Avoid using too many font weights on the same page.

\- Keep line heights comfortable and readable.

\- Use consistent capitalization across buttons and navigation.

\- Avoid excessively small text, particularly for ticket details and dashboard data.

\#\# 2.4 Spacing System

Use a consistent 4px-based spacing scale.

\| Token \| Value \| Typical Usage \|

\|---\|---:\|---\|

\| XS \| 4px \| Small icon gaps \|

\| SM \| 8px \| Compact internal spacing \|

\| MD \| 12px \| Form and component spacing \|

\| LG \| 16px \| Card padding and content gaps \|

\| XL \| 24px \| Section spacing \|

\| 2XL \| 32px \| Major content separation \|

\| 3XL \| 48px \| Large section spacing \|

\| 4XL \| 64px \| Hero and page-level spacing \|

\#\#\# Spacing Rules

\- Use consistent horizontal padding across related pages.

\- Maintain enough space between sections to avoid visual clutter.

\- Keep form fields and buttons comfortably separated.

\- Avoid unnecessarily large empty areas on mobile.

\- Use the same spacing scale across attendee and dashboard interfaces.

\#\# 2.5 Border Radius

\| Component \| Border Radius \|

\|---\|---:\|

\| Small Labels and Badges \| 6px \|

\| Input Fields \| 8px \|

\| Buttons \| 8–10px \|

\| Event Cards \| 12–16px \|

\| Dashboard Cards \| 12–16px \|

\| Modals and Dialogs \| 16px \|

\| Large Promotional Panels \| 16–20px \|

\| Ticket Pass \| 14–18px \|

Use rounded corners consistently. Avoid mixing sharp-edged and heavily rounded components without a clear reason.

\#\# 2.6 Elevation and Shadows

Use subtle shadows to separate content from the background.

\| Level \| Appearance \| Usage \|

\|---\|---\|---\|

\| Level 0 \| No shadow \| Flat sections and page backgrounds \|

\| Level 1 \| Very subtle shadow \| Standard cards and inputs \|

\| Level 2 \| Medium soft shadow \| Hovered cards and dropdowns \|

\| Level 3 \| Stronger shadow \| Modals, popovers, floating panels \|

Suggested shadow styles:

\- Level 1: \`0 2px 8px rgba(36, 27, 82, 0.06)\`

\- Level 2: \`0 5px 16px rgba(36, 27, 82, 0.10)\`

\- Level 3: \`0 10px 30px rgba(36, 27, 82, 0.16)\`

Do not apply heavy shadows to every component.

\---

\# 3\. Responsive Layout Rules

Eventra must provide a consistent experience across desktop, tablet, and mobile devices.

\#\# 3.1 Desktop Layout

Target width: 1024px and above.

\#\#\# Attendee Interface

\- Use a horizontal top navigation bar.

\- Place the Eventra logo on the left.

\- Place primary navigation links beside the logo.

\- Keep search, notifications, and profile actions on the right.

\- Use a centered content container with consistent horizontal spacing.

\- Display event cards in a multi-column grid.

\- Use large event banners for promotional content.

\#\#\# Organizer and Admin Dashboards

\- Use a fixed or persistent left sidebar.

\- Place the logo at the top of the sidebar.

\- Display dashboard navigation vertically.

\- Keep profile and notification controls in the top header.

\- Use the remaining content area for dashboard panels and tables.

\- Display statistics in horizontal card layouts.

\- Use charts and tables where they improve data visibility.

The organizer dashboard should follow the reference layout with a dark-indigo sidebar and light content area.

\#\# 3.2 Tablet Layout

Target width: 768px–1023px.

\- Reduce the number of event cards per row.

\- Maintain the horizontal attendee navigation where space permits.

\- Collapse less important navigation links into a menu when necessary.

\- Reduce dashboard grid columns.

\- Allow tables to scroll horizontally rather than compressing their contents.

\- Keep forms readable and avoid overly wide input fields.

\- Maintain consistent card spacing.

\#\# 3.3 Mobile Layout

Target width: below 768px.

\#\#\# Attendee Navigation

\- Replace the full desktop navigation with a compact mobile header.

\- Display the Eventra logo and essential actions.

\- Move secondary navigation into a mobile menu.

\- Keep event search easy to access.

\- Use a compact bottom navigation only if it improves the main attendee journey.

\- Avoid showing both a full mobile menu and an unnecessary bottom navigation.

\#\#\# Event Discovery

\- Display event cards in a single-column layout on narrow screens.

\- Use horizontally scrollable category filters where appropriate.

\- Keep event images prominent.

\- Place important information such as date, venue, and ticket price near the event title.

\- Ensure primary actions are easy to tap.

\#\#\# Organizer and Admin Dashboards

\- Collapse the desktop sidebar into a mobile drawer or menu.

\- Keep the page title and primary action visible.

\- Stack dashboard statistics vertically or use a compact two-column grid where space allows.

\- Convert wide tables into responsive layouts.

\- Use horizontally scrollable tables only when necessary.

\- Keep forms in a single-column layout.

\- Ensure important actions remain accessible without excessive scrolling.

\#\# 3.4 Responsive Grid Rules

\| Screen Size \| Event Grid \| Dashboard Statistics \|

\|---\|---\|---\|

\| Mobile \| 1 column \| 1–2 columns \|

\| Tablet \| 2 columns \| 2 columns \|

\| Desktop \| 3–4 columns \| 3–4 columns \|

These are layout targets, not fixed requirements. Adjust according to available content width.

\#\# 3.5 General Responsive Rules

\- Avoid horizontal page overflow.

\- Images must scale without distortion.

\- Buttons must have comfortable touch targets.

\- Forms must remain usable on smaller screens.

\- Modals should fit within the viewport.

\- Tables must remain readable.

\- Navigation should never overlap the main content.

\- Maintain consistent spacing and typography across breakpoints.

\---

\# 4\. Component Specifications

This section defines the appearance, behavior, and visual states of the major Eventra components.

\#\# 4.1 Navigation Bar

\#\#\# Desktop Appearance

\- Deep Indigo background.

\- Eventra logo on the left.

\- Navigation links such as Home, Events, About, and Profile.

\- Search bar with a subtle lighter-indigo background.

\- Notification icon and profile avatar on the right.

\- Active navigation link highlighted using Violet or a subtle accent indicator.

\#\#\# Interactive States

\*\*Default\*\*

\- White or muted-white navigation text.

\- Subtle background for search and profile controls.

\*\*Hover\*\*

\- Navigation text becomes brighter.

\- Interactive icons receive a subtle background highlight.

\*\*Active\*\*

\- Selected navigation item uses a clear Violet accent or underline.

\*\*Mobile\*\*

\- Compact header with logo and essential actions.

\- Secondary links available through a menu or drawer.

\#\# 4.2 Event Cards

Event cards are one of the most important components of the attendee experience.

\#\#\# Appearance

Each event card should contain:

\- Event cover image.

\- Event title.

\- Event date.

\- Venue or location.

\- Ticket price or free-entry label.

\- Event category badge.

\- Optional favorite action.

\- A clear action to view event details.

\#\#\# Layout

\- White card background.

\- Rounded corners.

\- Subtle border or shadow.

\- Event image displayed at the top.

\- Event information arranged below the image.

\- Violet used for links and important interactive elements.

\- Coral used selectively for promotional highlights.

\#\#\# Visual States

\*\*Default\*\*

\- Standard card elevation.

\- Full event information visible.

\*\*Hover\*\*

\- Slight elevation increase.

\- Subtle image zoom or visual emphasis.

\- Interactive elements become more prominent.

\*\*Favorited\*\*

\- Heart icon changes to the selected state.

\- Favorite state remains consistent when navigating between pages.

\*\*Sold Out\*\*

\- Display a clear Sold Out badge.

\- Disable the booking action.

\- Keep event details accessible.

\*\*Unavailable\*\*

\- Show an appropriate status label.

\- Do not allow users to proceed with unavailable ticket inventory.

\*\*Upcoming\*\*

\- Display the event's upcoming status where relevant.

\#\#\# Interactive Behavior

\- Clicking the event image or title opens the event detail page.

\- Clicking the favorite icon updates the favorite state.

\- Clicking the main action opens the event details.

\- Cards must not display misleading ticket availability.

\- Event status and availability must come from backend data.

\#\# 4.3 Category Filters

\#\#\# Appearance

\- Pill-shaped buttons.

\- White background by default.

\- Light border.

\- Small category icon where appropriate.

\- Compact text labels.

\#\#\# States

\*\*Default\*\*

\- White background.

\- Muted text.

\- Light border.

\*\*Hover\*\*

\- Soft Violet background.

\*\*Selected\*\*

\- Violet background.

\- White text.

\- Clear selected appearance.

\#\#\# Behavior

\- Selecting a category filters the visible events.

\- The selected category remains visually highlighted.

\- Users should be able to return to All Events.

\- Filters should remain usable on mobile through horizontal scrolling when needed.

\#\# 4.4 Search Bar

\#\#\# Appearance

\- Rounded input field.

\- Search icon.

\- Light background.

\- Subtle border.

\- Placeholder text such as "Search for events..."

\#\#\# States

\*\*Default\*\*

\- Muted placeholder.

\- Neutral border.

\*\*Focused\*\*

\- Violet border or focus ring.

\*\*Typing\*\*

\- Display entered text clearly.

\*\*No Results\*\*

\- Show a helpful empty state.

\- Provide an option to clear the search.

\#\#\# Behavior

\- Search should use relevant event information such as title and category.

\- Search results must reflect available backend data.

\- Do not show fabricated events or availability.

\#\# 4.5 Event Detail Page

\#\#\# Layout

The event detail page should prioritize event information and booking.

Main content:

\- Large event banner.

\- Event title and short description.

\- Date and time.

\- Venue.

\- Organizer information.

\- Event description.

\- Event highlights.

\- Ticket categories and prices.

On desktop, ticket selection may appear in a separate panel beside the main event information.

On mobile, the ticket selection panel should move below the event information or use a clear booking section.

\#\#\# Interactive Behavior

\- Users can select a ticket category.

\- Users can choose a permitted quantity.

\- The displayed amount updates based on the selected category and quantity.

\- Booking is disabled when the selected inventory is unavailable.

\- Booking requires authentication where applicable.

\- The backend must revalidate inventory before confirming a booking.

\#\# 4.6 Ticket Category Selection

\#\#\# Appearance

\- Display ticket categories as separate selectable options.

\- Show category name, price, and relevant description.

\- Use a radio-style selection indicator.

\- Highlight the selected category with a Violet border and subtle background.

\#\#\# States

\*\*Unselected\*\*

\- Neutral border.

\- White background.

\*\*Selected\*\*

\- Violet border.

\- Light Violet background.

\- Selected radio indicator.

\*\*Unavailable\*\*

\- Clearly marked as unavailable.

\- Selection disabled.

\*\*Limited Availability\*\*

\- Display a low-inventory message only when supported by actual inventory data.

\#\#\# Behavior

\- Only one ticket category is selected at a time unless the booking flow explicitly supports multiple categories.

\- Quantity controls must respect available inventory and configured limits.

\- The backend must validate all quantities and prices.

\---

\# 5\. Seat Selection Map

\*\*V1 STATUS: OUT OF SCOPE — DO NOT IMPLEMENT\*\*

Seat-level reservations and interactive seat maps are not part of the approved Eventra V1 scope.

Eventra V1 uses ticket-category inventory rather than individual seat inventory.

The following specification is retained only as a future design reference.

\#\#\# Future Appearance

If seat selection is introduced in a later version:

\- Display a clear seating layout.

\- Divide seats into understandable sections.

\- Use distinct colors for available, selected, reserved, and unavailable seats.

\- Include a legend explaining each seat state.

\- Display the selected seats and total price in a separate summary panel.

\- Provide a clear confirmation action.

\#\#\# Future Seat States

\| State \| Suggested Appearance \|

\|---\|---\|

\| Available \| Neutral or light color \|

\| Selected \| Violet \|

\| Reserved \| Orange \|

\| Unavailable \| Gray \|

\| Disabled \| Reduced opacity \|

\#\#\# Future Interaction

\- Clicking an available seat selects it.

\- Clicking a selected seat deselects it.

\- Unavailable seats cannot be selected.

\- The selected-seat summary updates immediately.

\- The backend must validate availability and prevent conflicting reservations.

\#\#\# V1 Implementation Rule

Do not create:

\- Interactive seat maps.

\- Seat-level inventory.

\- Seat locking.

\- Seat numbers in booking records.

\- Seat-selection routes or checkout steps.

Ticket categories and their available quantities are the only inventory selection mechanism in V1.

\---

\# 6\. Companion / Showmate Profiles

\*\*V1 STATUS: OUT OF SCOPE — DO NOT IMPLEMENT\*\*

Companion requests, showmate matching, and attendee matchmaking are not part of the approved Eventra V1 scope.

The following is a future design reference only.

\#\#\# Future Profile Card Appearance

If a companion/showmate feature is approved later, profile cards may contain:

\- Profile image or avatar.

\- Display name.

\- Short introduction.

\- Event of interest.

\- Relevant public interests.

\- A clear profile action.

\#\#\# Future Visual States

\*\*Default\*\*

\- White background.

\- Subtle border.

\- Rounded corners.

\*\*Hover\*\*

\- Slight elevation.

\- Clearer action visibility.

\*\*Request Pending\*\*

\- Display a Pending status.

\*\*Connected\*\*

\- Display an appropriate connection status.

\*\*Unavailable\*\*

\- Disable actions when the profile or request is unavailable.

\#\#\# Future Interaction

\- Users may view public profiles.

\- Users may send or manage companion requests.

\- Request status must be clearly displayed.

\- Privacy controls and permission checks must be enforced.

\#\#\# V1 Implementation Rule

Do not create:

\- Companion/showmate profile pages.

\- Matching algorithms.

\- Companion requests.

\- Connection workflows.

\- Matchmaking dashboards.

\- Companion-related database models or API endpoints.

These features require separate product approval before development.

\---

\# 7\. Digital Ticket Pass

The digital ticket pass is a core Eventra V1 component.

It should look professional, easy to read, and suitable for presentation at an event entrance.

\#\#\# Appearance

The ticket pass should contain:

\- Event name.

\- Event cover image or event artwork.

\- Event date and time.

\- Venue.

\- Attendee name.

\- Booking ID.

\- QR code.

\- Ticket category.

\#\#\# Layout

\- White ticket surface.

\- Rounded corners.

\- Subtle shadow.

\- Event artwork on the left or upper section.

\- Booking information in the main content area.

\- QR code displayed prominently on the right or lower section.

\- Deep Indigo and Violet for important text and accents.

\- Coral used sparingly for decorative highlights.

On mobile, the ticket should stack vertically while keeping the QR code large enough to scan.

\#\#\# Visual States

\*\*Confirmed\*\*

\- Display a clear Booking Confirmed message.

\- Show the generated QR code.

\- Display the booking details.

\*\*Pending Payment\*\*

\- Display a Pending status.

\- Do not provide a valid entry ticket before payment confirmation.

\*\*Payment Failed\*\*

\- Display a clear payment failure message.

\- Provide an appropriate retry action where permitted.

\*\*Used\*\*

\- Display a Used or Checked In status.

\- Prevent duplicate entry.

\*\*Invalid\*\*

\- Do not present an invalid ticket as confirmed.

\*\*Cancelled\*\*

\- Display the cancellation status.

\- Prevent entry verification.

\#\#\# Interactive Behavior

\- Users can open their ticket from booking history.

\- Users can download the ticket.

\- Users can access the QR code for scanning.

\- The QR code must contain a secure ticket identifier or token, not sensitive personal information.

\- Ticket validity must be checked by the backend.

\- A browser-side display or successful QR scan alone must never establish ticket validity.

\- A ticket becomes usable only after the booking is confirmed.

\- A used ticket must not be accepted again.

\#\#\# QR Verification States

\| Result \| Visual Treatment \|

\|---\|---\|

\| Valid Ticket \| Green success indicator \|

\| Invalid Ticket \| Red error indicator \|

\| Already Used \| Orange warning indicator \|

\| Wrong Event \| Red error indicator \|

\| Unconfirmed Booking \| Red or warning indicator \|

\| Cancelled Event \| Clear unavailable status \|

The verification result should display relevant ticket and attendee information without exposing unnecessary personal data.

\---

\# 8\. Organizer Dashboard Components

The organizer dashboard should follow the second reference image.

\#\# 8.1 Dashboard Layout

\- Deep Indigo left sidebar.

\- White or Off-White content area.

\- Profile and notification controls in the top header.

\- Main dashboard content arranged in clean cards.

\- Responsive charts and tables.

\#\#\# Sidebar Navigation

Expected navigation items:

\- Dashboard

\- My Events

\- Tickets

\- Attendees

\- Analytics

\- Settings

\- Logout

The active page should be highlighted using Violet.

\#\# 8.2 Statistics Cards

Display important organizer metrics such as:

\- Total Revenue.

\- Tickets Sold.

\- Active Events.

\#\#\# Appearance

\- White background.

\- Rounded corners.

\- Subtle shadow.

\- Small icon with a soft colored background.

\- Large metric value.

\- Supporting label.

\- Optional trend indicator when reliable data is available.

\#\#\# Behavior

\- Metrics must reflect actual backend data.

\- Loading states should use skeletons or placeholders.

\- Empty states should explain when no data is available.

\- Do not display fabricated revenue or ticket counts.

\#\# 8.3 Charts

Charts should be simple and readable.

Possible V1 dashboard information:

\- Ticket sales over time.

\- Event-wise registrations.

\- Revenue summaries for paid events.

\#\#\# Design Rules

\- Use Violet as the primary chart accent.

\- Use Coral and other supporting colors sparingly.

\- Keep chart labels readable.

\- Provide a useful empty state when there is no data.

\- Make charts responsive.

\#\# 8.4 Event Management Table

Display:

\- Event name.

\- Date.

\- Tickets sold.

\- Capacity or availability.

\- Event status.

\- Available actions.

\#\#\# States

\- Live.

\- Upcoming.

\- Pending Review.

\- Rejected.

\- Cancelled.

Use compact status badges with appropriate status colors.

Actions must respect organizer permissions and event status.

\#\# 8.5 Create Event Form

Follow the multi-step form layout shown in the reference image.

Suggested steps:

1\. Basic Information.

2\. Event Details.

3\. Tickets and Pricing.

4\. Review and Publish.

\#\#\# Form Design

\- Clear step indicator.

\- Visible step labels.

\- Consistent field spacing.

\- Required-field indicators.

\- Helpful placeholders.

\- Inline validation messages.

\- Clear Back, Cancel, and Continue actions.

\#\#\# Interaction States

\*\*Default\*\*

\- Neutral input border.

\*\*Focused\*\*

\- Violet border or focus ring.

\*\*Valid\*\*

\- Normal appearance or subtle success indicator.

\*\*Invalid\*\*

\- Red border and a clear validation message.

\*\*Disabled\*\*

\- Reduced emphasis and no interaction.

\#\#\# Behavior

\- Preserve entered data when moving between steps.

\- Validate required information before proceeding.

\- Allow users to review details before submission.

\- Display the appropriate moderation status after submission.

\- Do not publish an event if administrator approval is required.

\#\# 8.6 Ticket Management

Display ticket categories as individual cards or structured rows.

Each ticket category should show:

\- Ticket category name.

\- Price.

\- Total quantity.

\- Sold quantity.

\- Remaining quantity.

\- Edit action.

\#\#\# Visual Treatment

\- White card background.

\- Rounded corners.

\- Violet highlights.

\- Clear quantity indicators.

\- Optional progress bar for ticket sales.

\#\#\# Behavior

\- Organizers can manage permitted ticket categories.

\- Inventory updates must be validated by the backend.

\- Do not allow inventory changes that conflict with existing reservations or confirmed bookings.

\#\# 8.7 Attendee Management

Display a searchable attendee list containing relevant information:

\- Attendee name.

\- Email.

\- Ticket category.

\- Booking status.

\- Check-in status.

\#\#\# Behavior

\- Search by name or email.

\- Filter by relevant booking or check-in status.

\- Display checked-in and not-checked-in states clearly.

\- Restrict access to attendees belonging to the organizer's own events.

\---

\# 9\. QR Scanner Interface

The QR scanner should be designed for quick and reliable event-entry verification.

\#\#\# Appearance

\- Clear scanner area.

\- Camera permission and camera status indicator.

\- Visible scanning frame.

\- Event selector when the organizer manages multiple events.

\- Manual Booking ID lookup as a fallback.

\- Check-in count or attendance summary.

\#\#\# Scanner States

\*\*Camera Inactive\*\*

\- Explain that camera access is required.

\- Provide an option to enable camera access.

\*\*Camera Active\*\*

\- Display the camera feed.

\- Show a scanning frame.

\- Indicate that scanning is in progress.

\*\*Valid Ticket\*\*

\- Green success indicator.

\- Display attendee and ticket information.

\- Show an approved-entry message.

\*\*Invalid Ticket\*\*

\- Red error indicator.

\- Display a clear rejection message.

\*\*Already Used\*\*

\- Orange warning indicator.

\- Explain that the ticket has already been checked in.

\*\*Camera Error\*\*

\- Display a helpful error message.

\- Keep manual Booking ID lookup available.

\#\#\# Interaction Rules

\- Scan QR codes using browser-supported camera access.

\- Send scanned ticket identifiers to the backend for validation.

\- Validate event association and booking status.

\- Update attendance only after successful backend validation.

\- Prevent duplicate check-ins.

\- Ensure concurrent scans cannot mark the same ticket as valid more than once.

\---

\# 10\. Administrator Dashboard

The administrator dashboard should use the same dashboard design language as the organizer interface.

\#\#\# Layout

\- Deep Indigo sidebar.

\- Light content area.

\- Compact statistics cards.

\- Event moderation queue.

\- Recent user activity.

\- User management section.

\#\#\# Sidebar Navigation

\- Dashboard

\- Users

\- Event Moderation

\- Activity Logs

\- Logout

\#\#\# Event Moderation Queue

Display:

\- Event name.

\- Organizer.

\- Event date.

\- Current moderation status.

\- Approve action.

\- Reject action.

\#\#\# Interaction States

\*\*Pending\*\*

\- Orange status badge.

\*\*Approved\*\*

\- Green status badge.

\*\*Rejected\*\*

\- Red status badge.

\#\#\# Behavior

\- Administrators can review submitted events.

\- Approve and reject actions must require appropriate permissions.

\- Rejection should allow a reason to be recorded where supported.

\- Moderation actions should be recorded in activity logs.

\#\#\# User Management

Display:

\- User name.

\- Email.

\- Role.

\- Account status.

\- Available administrative actions.

Keep destructive actions visually distinct and require confirmation where appropriate.

\---

\# 11\. Buttons and Form Controls

\#\# 11.1 Primary Button

Appearance:

\- Violet background.

\- White text.

\- Rounded corners.

\- Medium font weight.

\- Subtle shadow where appropriate.

States:

\- Default.

\- Hover.

\- Focus.

\- Active.

\- Disabled.

\- Loading.

Use for the main action on a page, such as:

\- Explore Events.

\- Book Now.

\- Create Event.

\- Save Changes.

\- Approve Event.

\#\# 11.2 Secondary Button

Appearance:

\- White background.

\- Violet text.

\- Violet border.

Use for secondary actions such as:

\- Cancel.

\- Back.

\- View Details.

\- Edit.

\#\# 11.3 Coral CTA

Use Coral for selected promotional or high-visibility actions.

Do not use Coral for every primary button. Violet remains the main interactive color.

\#\# 11.4 Input Fields

All input fields should have:

\- Clear labels.

\- Consistent height.

\- Rounded corners.

\- Comfortable internal padding.

\- Visible focus state.

\- Clear validation feedback.

Never rely only on placeholder text as the field label.

\#\# 11.5 Dropdowns

\- White background.

\- Rounded corners.

\- Subtle border and shadow.

\- Clear selected value.

\- Visible hover and focus states.

\#\# 11.6 Modals and Confirmation Dialogs

Use modals for important actions that require user confirmation.

Examples:

\- Delete an event.

\- Reject an event.

\- Cancel a booking where cancellation is supported.

\- Confirm a sensitive administrative action.

Modals should contain:

\- Clear title.

\- Short explanation.

\- Primary action.

\- Secondary cancel action.

Avoid using modals for ordinary navigation.

\---

\# 12\. Loading, Empty, and Error States

Every major page and interactive component should have defined feedback states.

\#\# 12.1 Loading States

\- Use skeleton cards for event listings.

\- Use skeleton panels for dashboards.

\- Show button loading indicators during form submission.

\- Disable repeated submissions while an operation is processing.

\- Avoid blank pages during data loading.

\#\# 12.2 Empty States

Examples:

\*\*No Events\*\*

\- Display a helpful message.

\- Provide an option to explore other categories.

\*\*No Bookings\*\*

\- Explain that the user has not booked any events yet.

\- Provide a link to discover events.

\*\*No Organizer Events\*\*

\- Explain that no events have been created.

\- Provide a Create Event action.

\*\*No Attendees\*\*

\- Explain that no registrations are available yet.

\*\*No Search Results\*\*

\- Display a clear message.

\- Allow the user to clear the search.

\#\# 12.3 Error States

\- Display errors close to the relevant component.

\- Use simple and understandable language.

\- Preserve user-entered form data when possible.

\- Provide retry actions where appropriate.

\- Never display raw technical exceptions to users.

\---

\# 13\. Accessibility and Usability

Follow these rules throughout the platform:

\- Maintain sufficient text and background contrast.

\- Use semantic HTML elements.

\- Provide labels for all form controls.

\- Add accessible names to icon-only buttons.

\- Make interactive elements keyboard accessible.

\- Display visible keyboard focus indicators.

\- Do not communicate status using color alone.

\- Use meaningful alternative text for event images.

\- Keep buttons and links distinguishable.

\- Ensure mobile touch targets are comfortably sized.

\- Respect reduced-motion preferences.

\---

\# 14\. Animation and Micro-Interactions

Use subtle animations to make the interface feel responsive.

Recommended interactions:

\- Slight card elevation on hover.

\- Smooth color transitions on buttons.

\- Small scale or opacity changes for selected elements.

\- Smooth opening and closing of dropdowns and modals.

\- Subtle loading indicators.

\- Clear success feedback after booking or check-in.

Avoid:

\- Excessive bouncing or pulsing.

\- Large unnecessary page transitions.

\- Distracting background animations.

\- Animations that delay important actions.

Animation should support usability, not compete with content.

\---

\# 15\. Image and Asset Guidelines

Event imagery is an important part of Eventra's visual identity.

\#\#\# Event Images

\- Use high-quality event banners.

\- Maintain consistent image proportions within event cards.

\- Use suitable cropping with \`object-fit: cover\`.

\- Avoid stretching or distorting images.

\- Provide fallback images when an event has no uploaded banner.

\#\#\# Icons

\- Use one consistent icon library and visual style.

\- Prefer simple, recognizable icons.

\- Keep icon sizes consistent within similar components.

\- Avoid mixing unrelated icon styles.

\#\#\# Logo

Use the approved Eventra logo direction:

\- Indigo and vibrant coral location-pin/ticket concept.

\- Small center dot.

\- No star or sparkle symbol.

\- Maintain the approved logo proportions and colors.

Do not redesign the logo during page implementation.

\---

\# 16\. Design Consistency Rules

The following rules apply to every Eventra page:

1\. Use the approved Eventra color palette.

2\. Use Poppins and Inter consistently.

3\. Follow the same spacing and border-radius system.

4\. Reuse shared buttons, inputs, cards, badges, and navigation components.

5\. Maintain consistent visual hierarchy.

6\. Keep attendee pages visually connected to the organizer and admin dashboards.

7\. Use the same status colors for the same meanings.

8\. Ensure every interactive component has clear visual feedback.

9\. Make all major pages responsive.

10\. Avoid introducing new colors or component styles without a clear design reason.

\---

\# 17\. V1 Scope and Design Implementation Checklist

\#\# Required for Eventra V1

\- \[ \] Attendee navigation bar.

\- \[ \] Event discovery page.

\- \[ \] Event cards.

\- \[ \] Event category filters.

\- \[ \] Event search.

\- \[ \] Event detail page.

\- \[ \] Ticket category selection.

\- \[ \] Booking flow.

\- \[ \] Booking confirmation page.

\- \[ \] Digital ticket pass with QR code.

\- \[ \] Attendee booking history.

\- \[ \] Organizer sidebar and dashboard.

\- \[ \] Create and manage event forms.

\- \[ \] Ticket category management.

\- \[ \] Attendee management.

\- \[ \] QR scanner interface.

\- \[ \] Manual Booking ID lookup.

\- \[ \] Ticket verification result states.

\- \[ \] Administrator dashboard.

\- \[ \] Event moderation interface.

\- \[ \] User management.

\- \[ \] Activity logs.

\- \[ \] Responsive mobile layouts.

\- \[ \] Loading, empty, success, and error states.

\#\# Not Required for V1

\- \[ \] Interactive seat selection map.

\- \[ \] Seat-level reservations or seat locking.

\- \[ \] Companion/showmate profiles.

\- \[ \] Companion requests or matchmaking.

\- \[ \] Advanced social networking features.

\- \[ \] Dark mode.

\- \[ \] Advanced real-time collaboration.

\- \[ \] External notification infrastructure.

These features must not be added simply because they appear in a reference design or are mentioned as future possibilities.

\---

\# 18\. Final Instructions for the AI Coding Assistant

Use this document as the primary UI/UX design reference while developing Eventra.

Before implementing any page:

1\. Check the approved feature scope in \`PRD.md\`.

2\. Follow the technical decisions in \`TRD.md\`.

3\. Use the database structure and contracts in \`SCHEMA.md\`.

4\. Follow the user journeys and navigation in \`FLOW.md\`.

5\. Apply the visual rules and component specifications in this \`DESIGN.md\`.

Implementation requirements:

\- Build reusable components instead of duplicating styles.

\- Keep the interface consistent across all modules.

\- Prioritize the provided reference images for visual direction.

\- Use real backend data wherever available.

\- Do not hardcode dashboard statistics, ticket availability, booking status, or attendee information.

\- Ensure frontend states reflect actual backend responses.

\- Keep the interface responsive throughout development.

\- Do not introduce unapproved V1 features.

\- Do not sacrifice usability for visual effects.

The final result should feel like one cohesive event marketplace, not a collection of unrelated pages.

\*\*Eventra's visual identity should remain vibrant, modern, clean, and professional — making event discovery enjoyable while keeping booking and event management straightforward.\*\*

\*\*Discover. Book. Experience.\*\*

