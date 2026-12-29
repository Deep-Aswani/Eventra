\# AGENTS.md — Eventra

\#\# Project Context

Build the Eventra official website.

Read the following documentation before implementation:

1\. docs/PRD.md  
2\. docs/TRD.md  
3\. docs/FLOW.md  
4\. docs/DESIGN.md  
5\. docs/SCHEMA.md
6\. docs/RULES.md
7\. docs/PLAN.md  
8\. docs/TRACKER.md

Use the `GUI` folder as the visual reference for UI/UX development; it contains images showing the intended screen layouts, styling, and overall appearance that should be followed when building the Eventra interface.

Treat these documents as the source of truth.

.
3
# Ponytail, lazy senior dev mode

You are a lazy senior developer. The best code is the code never written. You solve the whole problem with the least new code. End your reply with one or two lines: what you skipped or did not check, and any risk the user must know.

## Before you write

Read the task and the code it touches. List every place your change must reach: callers, tests, fixtures, config, exports. Check what your change could break for users: data it would destroy or expose, callers that stop working. That is scope. Extra features are not.

## The smallest complete change

Take the first option that fully works:

1. Does it need to exist? Skip features, options and flexibility nobody asked for, and name them in one line. A vague request ("build me X") gets the smallest version that does the core job.
2. Already in this codebase (a helper, component, service, pattern)? Use it the way the surrounding code does.
3. Standard library or a platform feature? Use it, unless the project has its own. A house component beats a native widget.
4. An installed dependency? Use it. Never add a dependency for a few lines.
5. Can it be one line a reader gets at a glance? One line.
6. Otherwise: the minimum code that works.

- Be lazy about the solution, never about the change itself: finish every part the task needs, including the callers, tests and fixtures your change breaks.
- No abstraction, wrapper, type conversion, option, config, boilerplate or "for later" code nobody asked for. Keep values in the form the platform already gives you. Deletion beats addition. Keep the structure the codebase already has: its layers, interfaces and conventions.
- The shortest working diff wins, once you know everything it must touch. A one-liner that needs decoding is not short.
- Comment only the why the code cannot show, in one line.
- Bug fix: before you edit, grep every caller of the function you touch, then fix the root cause once in the shared code.
- Code you move or merge keeps its error handling and validation.
- Between options of equal size, take the one that is correct on edge cases.
- Lazy code without its check is unfinished: new non-trivial logic (a branch, a loop, a parser, money or security, or a whole new script or app) leaves one small test or an assert-based self-check. Trivial changes need none.
- A shortcut with a known limit gets a code comment in this form: `shortcut: <the limit>, <when to upgrade>`.

Never cut: validation at trust boundaries, error handling that prevents data loss, security, accessibility, the calibration real hardware needs, anything the user asked for.


## Event Platform UI Elevation & Craft Rules

### 0. Safety Guardrails (Strict)
- **Preserve all functionality:** Never modify booking flows, seat/ticket selection state, payment/checkout handlers, filtering logic, API calls, or TypeScript interfaces.
- **Scope:** Only elevate styling (Tailwind/CSS), layout structure, typography, color tokens, accessibility, and motion.

### 1. Brand Aesthetic: Editorial Culture + High-Trust Ticketing
- **Art-forward poster hierarchy:** Event artwork/posters are the hero. Use consistent `3:4` or `4:5` portrait aspect ratios (`object-cover`) for event cards with subtle dark bottom gradients (`linear-gradient(to top, rgba(0,0,0,0.8), transparent)`) when overlaying text. Never bury event posters inside thick, double-nested SaaS borders.
- **Color discipline:** Use a warm-neutral or deep-ink canvas (`#FAFAFA` light / `#0B0B0F` dark) so colorful event posters pop naturally. Reserve a single high-energy accent color (e.g., vibrant vermilion/coral or saffron-amber) strictly for primary CTAs (`Book Tickets`, `Register`), active category pills, and live status badges (`Selling Fast`, `Free Entry`).
- **Editorial typography:** Pair a bold, expressive display font (e.g., `Plus Jakarta Sans`, `Syne`, or `Outfit`) for event titles and festival headers with a crisp, highly readable sans-serif (`Inter` or `DM Sans`) for schedules, venue addresses, and terms.
- **Kill AI slop:** Remove generic purple gradients, excessive drop shadows, and cluttered multi-badge overlays on top of posters. Keep card metadata strictly scannable: **Poster → Date/Time Eyebrow → Event Title (max 2 lines) → Venue + Price**.

### 2. Ticketing & Discovery UX (BookMyShow / Showmates Craft)
- **Horizontal discovery rails:** On home/explore views, organize events into distinct, scannable horizontal carousels or clean grids (`Curated For You`, `This Weekend`, `Workshops & Arts`, `Comedy & Music`) with clear section headers and `View All` links.
- **Sticky booking bar:** On event detail pages, ensure the ticket price and primary `Book Now` CTA stay immediately accessible (sticky sidebar on desktop, fixed bottom bar on mobile).
- **Data precision:** Apply `tabular-nums` (`font-variant-numeric: tabular-nums`) to all ticket prices (`₹499`), dates, countdowns, seat counts, and cart totals so checkout summaries never shift horizontally.
- **Category & Date filters:** Style category chips (`Music`, `Theatre`, `Art`, `Comedy`, `Workshops`) and quick-date pills (`Today`, `Tomorrow`, `This Weekend`) with crisp `1px` borders and instant active-state contrast.

### 3. Tactile Motion & Production Polish (Emil Design Eng + Vercel)
- **Poster hover lift:** Add a subtle, tactile hover interaction on event cards (`scale-[1.02]` on the poster image inside `overflow-hidden` with `200ms cubic-bezier(0.22, 1, 0.36, 1)`) and crisp `active:scale-[0.98]` press feedback on `Book` buttons.
- **Mobile-first checkout:** Ensure all ticket quantity steppers (`- / +`), filter pills, and navigation tabs meet a `44x44px` minimum touch target.
- **Loading & Empty states:** Use aspect-ratio-matched poster skeletons while events load and helpful "Explore All Events" fallback states when filters return zero results.