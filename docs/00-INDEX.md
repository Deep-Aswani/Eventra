# Eventra documentation

This folder contains the project report, the product and technical specifications, implementation notes, and reference material for Eventra. The numbered documents provide a readable report sequence. The larger specification files preserve detailed requirements and design decisions used to build and review the application.

## Recommended reading order

| Order | Document | What it explains |
|---|---|---|
| 1 | [Introduction](01-INTRODUCTION.md) | Project context and audience |
| 2 | [Project definition](02-PROJECT-DEFINITION.md) | Problem, objectives, boundaries, and outcomes |
| 3 | [Project profile](03-PROJECT-PROFILE.md) | Project identity, deployment shape, and stakeholders |
| 4 | [Tools and technology](04-TOOLS-AND-TECHNOLOGY.md) | Runtime stack and purpose of each dependency |
| 5 | [Feasibility study](05-FEASIBILITY-STUDY.md) | Technical, operational, economic, and schedule considerations |
| 6 | [System modules](06-MODULES-OF-THE-SYSTEM.md) | Responsibilities and module boundaries |
| 7 | [System features](07-FEATURES-OF-THE-SYSTEM.md) | Capabilities and end-to-end results |
| 8 | [System users](08-USERS-OF-THE-SYSTEM.md) | Roles and server-enforced permissions |
| 9 | [Architecture](09-ARCHITECTURE-DIAGRAM.md) | Runtime components and request flow |
| 10 | [UML diagrams](10-UML-DIAGRAMS.md) | Actors, use cases, and domain relationships |
| 11 | [Database design](11-DATABASE-DESIGN.md) | Entities, relationships, and data integrity |
| 12 | [GUI design](12-GUI-DESIGN.md) | Screen references and interaction principles |
| 13 | [MIS reports](13-MIS-REPORTS-DESIGN.md) | Operational summaries, metrics, and report access |
| 14 | [Conclusion and future scope](14-CONCLUSION-AND-FUTURE-SCOPE.md) | Delivered scope, limitations, and possible next work |

## Detailed specifications

- [PRD](PRD.md) defines product goals, roles, feature requirements, and non-functional expectations.
- [TRD](TRD.md) records the technical stack, architecture, integration boundaries, and deployment requirements.
- [FLOW](FLOW.md) describes route behavior, user journeys, state changes, and failure handling.
- [DESIGN](DESIGN.md) contains visual direction and interface requirements.
- [SCHEMA](SCHEMA.md) describes the data model, integrity rules, and documented API contracts.
- [RULES](RULES.md) records security and implementation guardrails.
- [PLAN](PLAN.md) gives the phased development plan.
- [TRACKER](TRACKER.md) is the progress and handover record; check its dated entries before treating a task as current.
- [Stripe Test Mode](STRIPE_TEST_MODE.md) explains how to configure and test the payment integration without live charges.
- [OpenAPI](openapi.yaml) provides the machine-readable API document where an endpoint is represented there.

## How to interpret this set

The numbered report describes the current repository at a high level. The detailed files can include planned or future requirements as well as implemented behavior. A feature named in a specification should not be considered deployed solely because it appears in that document. Confirm the implementation in `backend/src/apps`, the rendered templates in `frontend/web/src/pages/templates`, the settings in `backend/src/config`, and the live service configuration before making an operational claim.

For a review, start with the numbered report, then use the linked detailed document for exact rules. Read the schema before proposing data changes, the flow document before changing user journeys, and the security rules before changing authorization or payment behavior. Deployment-specific values belong in the hosting providerâ€™s environment settings and must not be copied into these public documents.

## Diagrams and screen references

Mermaid diagrams are kept as text in the numbered architecture and UML documents so they can be reviewed in Git. Screen references are stored in [`screens/`](screens/), including the discovery, event details, booking, ticket, organizer, scanner, verification, and administrator views. These pictures communicate intended presentation; they do not replace route authorization, data validation, or current code behavior.

## Maintenance

When a documented behavior changes, update the closest numbered report and its detailed source document in the same change. Keep feature status explicit: implemented, configured but not verified, planned, and out of scope mean different things. Do not put account passwords, secret keys, webhook secrets, database credentials, or private customer data in this repository. The guide-provided certificate is intentionally absent until it is approved and supplied.
