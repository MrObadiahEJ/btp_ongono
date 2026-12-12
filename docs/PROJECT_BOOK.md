# CAMEROUN BTP ONGONO — SPRINT LOOPS PROJECT BOOK

> **Repository:** `cm_btp_ongono`  
> **Client:** Cameroun BTP Ongono  
> **Delivery partner:** MC LIVE TECH — Yaoundé, Cameroon  
> **Project:** Lightweight responsive company website / installable PWA  
> **Book format:** Consolidated Markdown edition  
> **Schema version:** 2  
> **Document status:** Initial planning baseline — pending client validation

---

## Document purpose and authority

This file consolidates the project's Sprint Loops Book into one Markdown document for convenient review and transfer into the private repository `cm_btp_ongono`.

The Book is organized around three durable project intents, a persistent work backlog, Sprint 0 research and plans, and the original client brief. The intent chapters define the outcomes and boundaries. The work and sprint sections describe planned execution; they are **not evidence that implementation, deployment or tests have already happened**.

The original cahier des charges is a proposal to be validated by the client. Its budget and schedule figures are indicative, not binding.

## Book navigation

1. [Project overview](#project-overview)
2. [Project intents](#project-intents)
   - [INT-0001 — Public website and lead capture](#int-0001--public-website-and-lead-capture)
   - [INT-0002 — Protected administration](#int-0002--protected-administration)
   - [INT-0003 — Economical bounded first release](#int-0003--economical-bounded-first-release)
3. [Persistent work backlog](#persistent-work-backlog)
4. [Completed work log](#completed-work-log)
5. [Sprint 0](#sprint-0)
   - [Sprint metadata](#sprint-0-metadata)
   - [Research report](#sprint-0-research-report)
   - [Build plan](#sprint-0-build-plan)
   - [Test plan](#sprint-0-test-plan)
6. [Open client decisions](#open-client-decisions)
7. [Original client cahier des charges](#appendix-a--original-client-cahier-des-charges)

---

## Project overview

Cameroun BTP Ongono requires a professional digital presence to present its company, services and real projects, and to make commercial contact easier. The initial release is planned as a responsive website that may be installable as a Progressive Web App where supported.

The public experience is intended for individuals, businesses, institutions, organizations, partners and suppliers. Visitors can browse information and submit quote or site-visit requests without creating an account. Only designated company personnel receive access to the protected administration area.

### Initial release at a glance

| Area | Planned scope |
|---|---|
| Public pages | Home, about, services, portfolio, contact and legal/privacy pages |
| Lead capture | Quote request and site-visit request forms |
| Contact | Phone, WhatsApp, e-mail and map link |
| Administration | Protected access, content management and request handling |
| Language | French at launch |
| Delivery | Responsive web application; PWA installation where supported |
| Public accounts | Not included |
| Booking | Site-visit requests require manual confirmation |
| Online payment | Not included |
| Native mobile apps | Not included |

### Delivery baseline

- **Indicative implementation budget:** 315,000–550,000 FCFA.
- **Indicative delivery duration:** 13–23 working days.
- Both figures are planning estimates only and must be confirmed after scope, content, hosting and commercial terms are approved.
- Domain, hosting, e-mail and maintenance may generate additional recurring costs.

---

# Project intents

Intent chapters are the durable authority for project outcomes, acceptance criteria, rationale, alternatives and consequences. The three initial intents are in the `planned` state because corresponding execution tasks have been placed in Sprint 0's build plan. They are not realized.



## INT-0001 — Public website and lead capture

# INT-0001 — Public website and lead capture

<!-- sprint-loop-intent-v2 -->
- **Intent ID:** INT-0001
- **State:** planned
- **Work evidence:** [Sprint 0 build plan](../sprints/s0/sprint-plans/build-plan.md#t-001-validate-client-content-and-publication-assets)
- **Completion evidence:** none
- **Code evidence:** none
- **Test evidence:** none
- **Documentation evidence:** [Client cahier des charges](../history/cahier-des-charges-cameroun-btp-ongono.md)

## Intent

Deliver a professional, lightweight, French-language public web presence for
Cameroun BTP Ongono that explains the company, presents its services and
authentic completed or ongoing projects, and makes it straightforward for
prospective customers and partners to contact the company or submit a request.

The public experience includes:
- Home page and company presentation.
- Service catalogue and project portfolio.
- Quote-request form and site-visit-request form.
- Contact information, phone and WhatsApp actions, e-mail and map link.
- Legal and privacy pages based on information validated by the client.

Public visitors do not need an account. A site-visit request is a request for a
preferred time, not a real-time booking. The company confirms or proposes a
different slot manually.

## Acceptance criteria

- The agreed public pages render and remain usable on supported mobile and
  desktop browsers.
- Services and portfolio entries can be browsed; portfolio images are not
  represented as company work unless the client confirms their authenticity
  and publication permission.
- A valid quote request is validated, stored with a reference and status, and
  produces a clear on-screen confirmation.
- A valid site-visit request is stored for manual handling; the interface does
  not imply that the requested slot is automatically reserved.
- Phone, WhatsApp, e-mail and map actions use client-confirmed contact details.
- French is the launch language; an English version is not part of the initial
  release unless separately approved.
- Page content and images are optimized for mobile connections.

## Rationale

The client brief prioritizes visibility, trust, portfolio presentation and
commercial contact. A focused public website meets these needs without the
cost and operational burden of separate native applications or a customer
account system.

## Alternatives

- Separate Android and iOS applications — deferred because a responsive web
  application/PWA covers the initial use case at lower implementation and
  maintenance cost.
- Public customer accounts — rejected for the first release because visitors
  can submit requests without registration.
- Real-time appointment booking — deferred; manual confirmation is simpler and
  avoids calendar integration and availability conflicts.

## Consequences

- The client must supply accurate company details, service descriptions,
  approved project photographs and publication permissions.
- The company is responsible for responding to incoming leads.
- The first release does not provide a customer portal or automated booking.
- Search-engine setup can be included, but no ranking is guaranteed.

## Transition history

- 2026-12-12: created as `proposed` from the supplied client cahier des charges.
- 2026-12-12: `proposed → planned` — Sprint 0 tasks T-001 and T-003 through
  T-006 were added to the build plan.


## INT-0002 — Protected administration

# INT-0002 — Protected administration

<!-- sprint-loop-intent-v2 -->
- **Intent ID:** INT-0002
- **State:** planned
- **Work evidence:** [Sprint 0 build plan](../sprints/s0/sprint-plans/build-plan.md#t-007-build-protected-administration)
- **Completion evidence:** none
- **Code evidence:** none
- **Test evidence:** none
- **Documentation evidence:** [Client cahier des charges](../history/cahier-des-charges-cameroun-btp-ongono.md)

## Intent

Provide a small, protected administration area for designated Cameroun BTP
Ongono staff. Authorized users can maintain public content and process incoming
quote and site-visit requests. No public visitor or customer account is created.

The initial role model is intentionally limited to an administrator and,
if needed, a content/commercial manager. More granular permissions require a
separate decision based on actual staff workflows.

## Acceptance criteria

- Only authenticated, authorized administrators can access the administration
  area and submitted prospect information.
- Administrators can create, edit, publish, hide and remove service entries.
- Administrators can create and update portfolio entries and their photographs.
- Authorized staff can list, search, filter and update request statuses and add
  internal notes.
- Site-visit requests can be marked confirmed, refused or to be rescheduled.
- Contact details and enabled content modules can be maintained by authorized
  staff.
- Unauthorized requests to protected pages and records are rejected.

## Rationale

The company needs to keep its service and project information current and
follow up on leads without requiring a costly full CRM.

## Alternatives

- Public user accounts and a customer dashboard — excluded from the first
  release.
- Full CRM, workforce management or accounting — outside the current scope.
- Complex permission hierarchy — deferred until the number of administrators
  and their responsibilities justify it.

## Consequences

- The client must nominate the initial administrators and provide working
  e-mail/contact details.
- Access credentials must be handled securely.
- The company remains responsible for the accuracy and timely processing of
  requests.

## Transition history

- 2026-12-12: created as `proposed` from the supplied client cahier des charges.
- 2026-12-12: `proposed → planned` — Sprint 0 task T-007 was added to the build
  plan.


## INT-0003 — Economical, bounded first release

# INT-0003 — Economical, bounded first release

<!-- sprint-loop-intent-v2 -->
- **Intent ID:** INT-0003
- **State:** planned
- **Work evidence:** [Sprint 0 build plan](../sprints/s0/sprint-plans/build-plan.md#t-002-confirm-release-boundaries-and-technical-decisions)
- **Completion evidence:** none
- **Code evidence:** none
- **Test evidence:** none
- **Documentation evidence:** [Client cahier des charges](../history/cahier-des-charges-cameroun-btp-ongono.md)

## Intent

Keep the first release technically simple, maintainable and proportionate to
the client's initial budget. Prefer a single responsive web application that
may be installable as a PWA, a lightweight server/API, a relational database,
optimized image storage and modest hosting with HTTPS and backups.

The exact framework, hosting provider, database deployment and e-mail provider
must be selected after checking compatibility, cost, data location, quotas,
maintenance and operational access. No particular vendor or framework is
mandated by the client brief.

## Acceptance criteria

- One responsive web application serves the public experience; separate native
  Android and iOS applications are not required.
- Public browsing and request submission do not require customer registration.
- The first release has no online payment, real-time synchronized booking
  calendar, customer portal, advanced CRM, stock/accounting/payroll module,
  native app-store publication or deferred offline form synchronization.
- Forms are only reported as submitted after server confirmation.
- HTTPS, server-side validation, administrator access control, anti-spam
  measures, upload restrictions and a tested backup/restore procedure are
  included in the production readiness checklist.
- External recurring charges and free-tier limits are disclosed to the client
  before production deployment.
- The implementation estimate remains a planning range, not a fixed quotation,
  until scope, content, hosting and payment terms are approved.

## Rationale

The source brief explicitly prioritizes a low-cost first release and postpones
advanced capabilities. A bounded architecture reduces initial build and
operational costs while preserving a path for later extensions.

## Alternatives

- Build every possible feature in version 1 — rejected because it increases
  cost, delivery time and maintenance burden.
- Treat free hosting as permanently guaranteed — rejected because quotas,
  availability and provider terms may change.
- Select a framework before technical validation — rejected; the brief leaves
  the final technology choice to the provider after cost and maintenance review.

## Consequences

- Some workflows remain manual, especially visit confirmation and lead
  follow-up.
- Hosting, domain, e-mail and maintenance costs may recur.
- Any additional feature requires separate analysis, estimate and written
  approval.
- The source estimate of 315,000–550,000 FCFA is indicative and must not be
  presented as a binding quote.

## Transition history

- 2026-12-12: created as `proposed` from the supplied client cahier des charges.
- 2026-12-12: `proposed → planned` — Sprint 0 task T-002 was added to the build
  plan.


# Persistent work backlog

# Agent Tasks (Persistent Backlog)

Tasks below are planned work, not claims of completed implementation. Sprint
0's build plan is the execution authority for this initial batch.

- [ ] T-001 (backlog) [intent: INT-0001]: validate company identity, contacts,
  service catalogue, intervention areas, team details, project photographs and
  publication permissions with the client — touches: client-provided content,
  docs/
- [ ] T-002 (backlog) [intent: INT-0003]: confirm release boundaries and record
  the selected frontend, backend/API, database, image storage, hosting, e-mail,
  backup and deployment decisions with cost assumptions — touches: docs/
- [ ] T-003 (backlog) [intent: INT-0001]: define page structure and responsive
  user journeys for home, about, services, portfolio, quote request, visit
  request, contact and legal pages — touches: frontend/
- [ ] T-004 (backlog) [intent: INT-0001]: implement the public responsive pages
  and lightweight navigation using client-approved content — touches:
  frontend/
- [ ] T-005 (backlog) [intent: INT-0001]: implement quote-request and
  site-visit-request validation, persistence, reference/status and clear
  confirmation behaviour — touches: frontend/, backend/, database/
- [ ] T-006 (backlog) [intent: INT-0001]: implement contact actions, basic SEO
  metadata, sitemap/robots configuration and optimized project images —
  touches: frontend/, public/
- [ ] T-007 (backlog) [intent: INT-0002]: implement protected administrator
  authentication and the agreed minimum content/request management workflows —
  touches: frontend/admin/, backend/, database/
- [ ] T-008 (backlog) [intent: INT-0002, INT-0003]: verify access control,
  server-side validation, anti-spam controls, upload restrictions, HTTPS,
  backups and restoration readiness — touches: backend/, deployment/, tests/
- [ ] T-009 (backlog) [intent: INT-0001, INT-0002, INT-0003]: run responsive,
  functional, security and acceptance checks; resolve in-scope defects and
  prepare the handover documentation — touches: tests/, docs/


# Completed work log

# Completed Tasks Log (Append-Only)

No implementation tasks have been marked complete in this initial documentation
bootstrap. Add entries here only after the corresponding work is actually
completed and committed, including date, files and commit reference.


# Sprint 0

Sprint 0 establishes the documentation baseline and prepares the first implementation plan. It is not a completed implementation sprint.

## Sprint 0 metadata

# Sprint 0 Meta

- **Sprint number:** 0
- **Book schema version:** 2
- **Start timestamp:** 2026-12-12T18:00:00Z
- **End timestamp:** (filled at Loop Phase)
- **Model:** GPT-6
- **Bundle version:** not yet recorded — confirm from the installed Sprint Loops bundle
- **Exit status:** in-progress
- **Token count:** not observable
- **Summary:** Establish the project documentation baseline and prepare the
  first implementation plan for Cameroun BTP Ongono.
- **Intents:** [INT-0001](../../intents/INT-0001-public-website-and-lead-capture.md),
  [INT-0002](../../intents/INT-0002-protected-administration.md),
  [INT-0003](../../intents/INT-0003-economical-first-release.md)
- **Completion evidence:** none — sprint documentation is a draft and no
  implementation or verification is claimed.
- **Checkpoint:** not opened

## Blockages

- Client confirmation is still required for company content, contact details,
  portfolio assets, legal/privacy wording, administrators, domain/hosting and
  budget/payment terms.
- Final technology/provider choices remain open pending cost and compatibility
  checks.

## Sprint 0 research report

# Sprint 0 Research Report

## Objective

Translate the supplied functional, technical and budget cahier des charges
into a Sprint Loops Project Book without inventing implementation evidence or
silently expanding the approved first-release scope.

## Source baseline

Primary source: `docs/history/cahier-des-charges-cameroun-btp-ongono.md`,
version 1.1, December 2026, status “Proposition à valider par le client”.

The source describes a public company website for Cameroun BTP Ongono with:
company presentation, service catalogue, project portfolio, quote requests,
site-visit requests, contact actions and a protected administration area.

## Confirmed scope from the source

- Responsive web application, optionally installable as a PWA.
- French launch language.
- No public customer accounts.
- Public quote-request and site-visit-request forms.
- Manual confirmation of requested site-visit dates.
- Admin access for designated company personnel.
- Service and portfolio content management.
- Contact via phone, WhatsApp, e-mail and map link.
- Lightweight architecture and mobile-conscious performance.
- HTTPS, access control, server-side validation, anti-spam, upload limits,
  backups and privacy information are required considerations.

## Explicit first-release exclusions

No native Android/iOS app, customer portal, online payment, real-time calendar
synchronization, construction-site tracking, inventory/accounting/payroll,
electronic signature, WhatsApp Business API/SMS automation, advanced CRM,
marketplace or offline form synchronization.

## Cost and schedule baseline

The source provides an indicative implementation range of 315,000–550,000 FCFA
and an indicative duration of 13–23 working days. These are planning estimates,
not a binding quote or guaranteed delivery date. Domain, hosting, e-mail and
maintenance may incur separate costs.

## Open questions / client confirmations

1. Official logo, brand colours and approved visual references.
2. Correct phone, WhatsApp, e-mail, address and opening hours.
3. Final service descriptions, categories and any publishable price ranges.
4. Real project photos, locations, dates, statuses and publication permissions.
5. Company history, team details, equipment and intervention areas.
6. Person responsible for manually confirming site visits.
7. Mailbox monitored for notifications.
8. Domain, hosting account ownership, recurring costs and payment responsibility.
9. Named administrators and their roles.
10. Final budget, payment schedule, acceptance process and maintenance terms.
11. Client-approved legal notice and privacy/retention wording.

## Technical decision status

The source leaves final technology selection to the provider after checking
cost, maintainability and free-tier limitations. Therefore this Book does not
mandate a framework, hosting vendor, database host or e-mail vendor.

## Findings and constraints

- Treat a site-visit form as a request, not a confirmed booking.
- Do not publish illustrative images as if they were completed company projects.
- Do not promise a 24-hour response unless the company confirms it can meet it.
- A form is successful only after the server confirms receipt.
- Free hosting and e-mail tiers must not be represented as permanent guarantees.
- Do not claim implementation, test results, backups or deployment until evidence
  exists in the repository.

## Research conclusion

The source brief is sufficient to plan a small first release. Development should
not begin until the client confirms the open content, access, hosting and
commercial items that materially affect implementation and acceptance.

## Sprint 0 build plan

# Sprint 0 Build Plan

## Intents

- [INT-0001](../../../intents/INT-0001-public-website-and-lead-capture.md) —
  state: planned; acceptance criteria covered: public pages, portfolio,
  contact, quote requests and site-visit requests.
- [INT-0002](../../../intents/INT-0002-protected-administration.md) —
  state: planned; acceptance criteria covered: protected administration,
  content management and request handling.
- [INT-0003](../../../intents/INT-0003-economical-first-release.md) —
  state: planned; acceptance criteria covered: bounded scope, economical
  architecture and production readiness.

## Schema Tree

- Sprint Goal: establish a client-confirmed, economical first release.
  - Discovery and decisions
    - T-001: validate client content and publication assets
    - T-002: confirm release boundaries and technical decisions
  - Public experience
    - T-003: define public information architecture and journeys
    - T-004: implement responsive public pages
    - T-005: implement quote and visit request flows
    - T-006: implement contact actions and basic SEO
  - Administration and readiness
    - T-007: build protected administration
    - T-008: verify security and operational safeguards
    - T-009: run acceptance checks and prepare handover

## Execution Sequence

### T-001: Validate client content and publication assets
- **Intent:** [INT-0001](../../../intents/INT-0001-public-website-and-lead-capture.md)
- **Touches:** client-provided content, docs/
- **Depends on:** none
- **Acceptance criterion:** company identity, services, contacts, intervention
  areas, portfolio assets and publication permissions are confirmed.
- **Success criterion (EARS):**
  - **WHEN** the client content review is completed, **THEN** the project
    **SHALL** have a recorded approved-content checklist.
  - **WHEN** a portfolio image has no confirmed publication permission,
    **THEN** the content workflow **SHALL** keep it out of public release.
- **Notes:** This is a client-input task; do not invent missing company facts.

### T-002: Confirm release boundaries and technical decisions
- **Intent:** [INT-0003](../../../intents/INT-0003-economical-first-release.md)
- **Touches:** docs/
- **Depends on:** T-001
- **Acceptance criterion:** the v1 scope and external cost assumptions are
  documented and approved before implementation.
- **Success criterion (EARS):**
  - **WHEN** a technical provider or framework is selected, **THEN** the
    decision record **SHALL** include cost, limits, maintenance and portability.
  - **WHEN** a requested feature is outside the v1 exclusions/boundaries,
    **THEN** the scope record **SHALL** require separate estimate and approval.
- **Notes:** No vendor or framework is prescribed by the client brief.

### T-003: Define public information architecture and user journeys
- **Intent:** [INT-0001](../../../intents/INT-0001-public-website-and-lead-capture.md)
- **Touches:** frontend/, docs/
- **Depends on:** T-001
- **Acceptance criterion:** the page map covers the agreed public modules and
  the visitor can reach a relevant contact/request action.
- **Success criterion (EARS):**
  - **WHEN** a visitor opens the site on a supported mobile or desktop browser,
    **THEN** the navigation **SHALL** expose the agreed public pages.
  - **WHEN** a visitor views a service or project, **THEN** the page
    **SHALL** provide a clear path to contact or request a quote.
- **Notes:** French is the launch language.

### T-004: Implement responsive public pages
- **Intent:** [INT-0001](../../../intents/INT-0001-public-website-and-lead-capture.md)
- **Touches:** frontend/
- **Depends on:** T-002, T-003
- **Acceptance criterion:** approved home, about, services, portfolio, contact
  and legal content is presented responsively.
- **Success criterion (EARS):**
  - **WHEN** a supported viewport is used, **THEN** the public interface
    **SHALL** remain readable and operable without horizontal overflow.
  - **WHEN** a project image is displayed, **THEN** the page **SHALL** use an
    optimized image and truthful project attribution.
- **Notes:** Testimonials/news are optional if authentic content is supplied.

### T-005: Implement quote and site-visit request flows
- **Intent:** [INT-0001](../../../intents/INT-0001-public-website-and-lead-capture.md)
- **Touches:** frontend/, backend/, database/
- **Depends on:** T-002, T-004
- **Acceptance criterion:** valid requests are stored and visible to authorized
  staff; visitors receive accurate confirmation.
- **Success criterion (EARS):**
  - **WHEN** a valid quote request is accepted by the server, **THEN** the
    system **SHALL** store it with a reference, timestamp and status.
  - **WHEN** the server has not confirmed receipt, **THEN** the interface
    **SHALL NOT** tell the visitor that the request was submitted.
  - **WHEN** a site-visit request is submitted, **THEN** the system
    **SHALL** describe it as pending manual confirmation.
- **Notes:** File attachments are conditional on the approved hosting and
  budget; do not silently include them if they exceed the agreed scope.

### T-006: Implement contact actions and basic SEO
- **Intent:** [INT-0001](../../../intents/INT-0001-public-website-and-lead-capture.md)
- **Touches:** frontend/, public/
- **Depends on:** T-001, T-004
- **Acceptance criterion:** confirmed contact actions work and technical SEO
  foundations are present.
- **Success criterion (EARS):**
  - **WHEN** confirmed contact details are configured, **THEN** the site
    **SHALL** expose working phone, WhatsApp and e-mail actions.
  - **WHEN** public pages are deployed, **THEN** the site **SHALL** expose
    page titles, descriptions, image alternatives, sitemap and robots rules.
- **Notes:** No search ranking is guaranteed.

### T-007: Build protected administration
- **Intent:** [INT-0002](../../../intents/INT-0002-protected-administration.md)
- **Touches:** frontend/admin/, backend/, database/
- **Depends on:** T-002, T-005
- **Acceptance criterion:** authorized staff can manage content and process
  requests; unauthorized visitors cannot access protected records.
- **Success criterion (EARS):**
  - **WHEN** an unauthenticated or unauthorized user requests an admin resource,
    **THEN** the backend **SHALL** reject access.
  - **WHEN** an authorized manager updates a service or project,
    **THEN** the system **SHALL** persist the change and apply its publication
    status.
  - **WHEN** an authorized staff member updates a lead status,
    **THEN** the system **SHALL** retain the updated status and internal note.
- **Notes:** Start with the minimum roles justified by the client's staff.

### T-008: Verify security and operational safeguards
- **Intent:** [INT-0002](../../../intents/INT-0002-protected-administration.md),
  [INT-0003](../../../intents/INT-0003-economical-first-release.md)
- **Touches:** backend/, deployment/, tests/
- **Depends on:** T-005, T-007
- **Acceptance criterion:** production-readiness safeguards are verified and
  documented.
- **Success criterion (EARS):**
  - **WHEN** invalid or oversized form/file input is submitted, **THEN** the
    server **SHALL** reject it safely with a clear validation result.
  - **WHEN** a backup is designated as the recovery source, **THEN** the
    operator **SHALL** demonstrate a restoration procedure before handover.
  - **WHEN** the site is deployed to production, **THEN** the deployment
    **SHALL** use HTTPS.
- **Notes:** Review applicable Cameroon data-protection requirements before
  finalizing the privacy notice and retention period.

### T-009: Run acceptance checks and prepare handover
- **Intent:** [INT-0001](../../../intents/INT-0001-public-website-and-lead-capture.md),
  [INT-0002](../../../intents/INT-0002-protected-administration.md),
  [INT-0003](../../../intents/INT-0003-economical-first-release.md)
- **Touches:** tests/, docs/
- **Depends on:** T-004, T-005, T-006, T-007, T-008
- **Acceptance criterion:** the agreed acceptance checklist passes and the
  administrator documentation is delivered.
- **Success criterion (EARS):**
  - **WHEN** the acceptance suite is run against the release candidate,
    **THEN** each in-scope criterion **SHALL** have a recorded pass, fail or
    explicitly accepted deferral.
  - **WHEN** the handover is completed, **THEN** the client **SHALL** receive
    administrator instructions and a walkthrough.
- **Notes:** Do not mark an intent realized without completion and code, test
  or documentation evidence.

## Sprint 0 test plan

# Sprint 0 Test Plan

## Intents
- [INT-0001](../../../intents/INT-0001-public-website-and-lead-capture.md)
- [INT-0002](../../../intents/INT-0002-protected-administration.md)
- [INT-0003](../../../intents/INT-0003-economical-first-release.md)

## Verification approach

This is a planned test strategy. No tests have been run as part of creating
these documents. Record actual results in
`docs/sprints/s0/sprint-tests/test-report.md` after implementation.

## Planned checks

| Test ID | Area | Scenario | Expected result |
|---|---|---|---|
| test_public_responsive_layout | UI | Open public pages on mobile and desktop viewports | Content is readable, controls usable, no unintended horizontal overflow |
| test_services_and_portfolio | Content | Browse service and project listings | Approved content is visible; unpublished content remains hidden |
| test_quote_request_validation | Form | Submit valid and invalid quote requests | Valid request is persisted; invalid data is rejected with clear feedback |
| test_visit_request_pending_state | Form | Submit a site-visit preference | Request is stored as pending manual confirmation; no false booking confirmation |
| test_server_confirmed_submission | Reliability | Simulate server rejection or unavailable API | UI does not claim successful submission |
| test_contact_actions | Integration | Activate phone, WhatsApp, e-mail and map actions | Links use the client-confirmed values and open expected handlers |
| test_admin_authentication | Security | Request admin resources without valid authorization | Access is rejected |
| test_admin_content_permissions | Admin | Authorized staff create/update/hide content | Changes persist and publication state is respected |
| test_request_access_control | Security | Attempt to read leads as an unauthorized user | Lead data is not disclosed |
| test_input_and_upload_limits | Security | Submit invalid input or disallowed/oversized files | Server rejects input safely |
| test_backup_restore | Operations | Restore a designated backup in a controlled environment | Data restoration procedure succeeds and is documented |
| test_seo_basics | SEO | Inspect page metadata, sitemap and robots rules | Required technical SEO artifacts are present |

## Acceptance mapping

- INT-0001: responsive pages, services, portfolio, quote flow, visit flow,
  contact actions and accurate submission feedback.
- INT-0002: protected admin access, content operations and request handling.
- INT-0003: excluded v1 features remain absent; security, HTTPS, backup and
  recurring-cost disclosures are documented.

## Exit conditions

- Each planned test has an observed result and evidence reference.
- Failures are linked to affected intent acceptance criteria.
- A test critique is recorded with concerns and a confidence verdict.
- No intent is marked `realized` solely because its plan exists.

# Open client decisions

The following items must be confirmed before they are treated as approved project inputs:

1. Official logo, brand colours and approved visual references.
2. Correct phone, WhatsApp, e-mail, address and opening hours.
3. Final service descriptions, categories and any publishable price ranges.
4. Authentic project photographs, locations, dates, statuses and publication permissions.
5. Company history, team details, equipment and intervention areas.
6. Person responsible for manually confirming site visits.
7. Mailbox monitored for request notifications.
8. Domain and hosting account ownership, recurring costs and payment responsibility.
9. Named administrators and their roles.
10. Final budget, payment schedule, acceptance process and maintenance terms.
11. Client-approved legal notice and privacy/retention wording.

## Technical decision status

The client brief does not mandate a framework, hosting vendor, database host or e-mail provider. The delivery partner must select these after checking cost, compatibility, maintainability, portability, data location, quotas and operational access. Free-tier services must not be represented as permanently guaranteed.

## Project-wide constraints

- Do not invent missing company facts, contact details, credentials or project references.
- Do not publish illustrative images as if they were projects executed by the company.
- Treat a site-visit submission as a request pending manual confirmation, not a booking.
- Do not promise a 24-hour response unless the company confirms it can meet that commitment.
- A form is successful only after the server confirms receipt.
- Do not claim implementation, tests, backups, restoration or deployment until evidence exists.
- Any feature outside the first-release boundaries requires separate analysis, estimate and written approval.

---

# Appendix A — Original client cahier des charges

The following is the supplied source document, preserved verbatim as the baseline from which the initial intents and plans were derived.

---


# CAHIER DES CHARGES FONCTIONNEL, TECHNIQUE ET ESTIMATIF

## CAMEROUN BTP ONGONO
> *« Construire durable, livrer fiable »*

| Rubrique | Détails |
| :--- | :--- |
| **Client** | Cameroun BTP Ongono |
| **Prestataire** | MC LIVE TECH - Yaoundé, Cameroun |
| **Nature** | Plateforme web responsive / PWA légère |
| **Version** | 1.1 - cadrage économique |
| **Date** | Décembre 2026 |
| **Statut** | Proposition à valider par le client |

*Document de cadrage destiné à définir le périmètre fonctionnel, les choix techniques économiques, les livrables, les hypothèses, les limites et une première estimation budgétaire. Les montants sont indicatifs et devront être confirmés après validation du contenu et des conditions d'hébergement.*

---

## SYNTHÈSE ET ORIENTATION ÉCONOMIQUE

Le projet consiste à créer une présence numérique professionnelle pour **Cameroun BTP Ongono**, avec une vitrine publique, un portfolio, des formulaires de contact et de demande de devis, ainsi qu'un petit espace d'administration.

Pour maîtriser le budget, la première version sera conçue comme une **application web responsive installable** (PWA lorsque le navigateur le permet), et non comme deux applications natives distinctes Android et iOS.

**Aucun compte client ne sera créé dans la première version.** Les visiteurs pourront consulter le contenu et envoyer une demande sans inscription ni connexion. Seuls les administrateurs et membres autorisés de l'entreprise disposeront d'un accès sécurisé à l'administration.

Le principe de réalisation est de retenir la solution la plus simple qui couvre les besoins essentiels, d'éviter les abonnements et intégrations coûteux lorsqu'une alternative légère existe, et de reporter les fonctions avancées à une phase ultérieure.

---

## 1. CONTEXTE, VISION ET OBJECTIFS

### 1.1 Contexte
Cameroun BTP Ongono est une entreprise camerounaise intervenant dans le bâtiment et les travaux publics. Elle souhaite disposer d'une plateforme claire et professionnelle pour présenter ses activités, montrer ses réalisations et faciliter la prise de contact avec de nouveaux clients.

### 1.2 Objectif général
Mettre en place une vitrine numérique efficace qui améliore la visibilité de l'entreprise et transforme les visites en prises de contact et demandes commerciales exploitables.

### 1.3 Objectifs spécifiques
* Présenter l'entreprise, ses compétences, ses services et ses zones d'intervention.
* Afficher des réalisations réelles avec photographies et informations utiles.
* Recevoir des demandes de devis via un formulaire simple.
* Recevoir des demandes de visite de chantier sans calendrier complexe.
* Faciliter les contacts par téléphone, WhatsApp et e-mail.
* Permettre aux responsables de modifier les contenus et de consulter les demandes.
* Garantir une utilisation fluide sur téléphone, ordinateur et connexion mobile limitée.

---

## 2. PUBLICS CIBLES

* **Particuliers :** construction de maison, clôture, rénovation et finitions.
* **Entreprises :** bâtiments professionnels, aménagements, travaux et entretien.
* **Institutions et organisations :** projets de construction, voirie et infrastructures.
* **Partenaires et fournisseurs :** consultation des compétences et références de l'entreprise.

---

## 3. PÉRIMÈTRE DE LA VERSION 1

| Module | Inclus dans la première version |
| :--- | :--- |
| **Accueil et présentation** | Bannière, présentation, services mis en avant, réalisations récentes, appels à l'action. |
| **À propos** | Histoire, mission, valeurs, équipe et zones d'intervention selon les contenus fournis. |
| **Services** | Catalogue classé par catégories, fiches descriptives et bouton de demande de devis. |
| **Réalisations** | Galerie filtrable simple, fiche projet, photos, lieu et période. |
| **Demande de devis** | Formulaire public, validation, enregistrement et notification à l'entreprise. |
| **Demande de visite** | Formulaire de demande de rendez-vous ; confirmation manuelle par l'entreprise. |
| **Contact** | Téléphone, lien WhatsApp, e-mail, adresse et carte/lien cartographique. |
| **Administration** | Connexion des administrateurs, gestion des contenus et consultation des demandes. |
| **Pages légales** | Mentions légales et politique de confidentialité à partir des informations validées. |

---

## 4. FONCTIONNALITÉS DÉTAILLÉES

### 4.1 Accueil
* Logo, menu, slogan et photographie principale réelle.
* **Présentation courte :** *« Cameroun BTP Ongono, votre partenaire BTP au Cameroun. De la fondation aux finitions, nous construisons vos projets avec rigueur, transparence et respect des délais. »*
* Boutons d'action : « Demander un devis », « Nos services » et « Nos réalisations ».
* Services principaux, projets sélectionnés, arguments de confiance et coordonnées.
* Chiffres clés uniquement s'ils sont justifiés par des données communiquées par le client.

### 4.2 Présentation de l'entreprise
* Afficher l'historique, la mission, les valeurs, l'équipe, les équipements, les informations administratives publiables, le siège et les zones d'intervention. 
* Les informations sensibles ou non confirmées ne seront pas publiées.

### 4.3 Catalogue des services
* **Gros œuvre :** fondations, terrassement, élévation, dallage et maçonnerie.
* **Second œuvre :** électricité, plomberie, carrelage, peinture et menuiserie.
* **Travaux publics et VRD :** voirie, aménagement extérieur, réseaux et assainissement.
* **Rénovation et finitions :** réhabilitation, modernisation, réparation et finitions.
* **Études, plans et devis :** études techniques, plans et estimation des coûts.

Chaque fiche service comprendra un titre, une description courte, une description détaillée, une ou plusieurs images, les prestations associées et un bouton de contact/devis. Les prix ne seront affichés que si le client fournit des fourchettes fiables.

### 4.4 Portfolio
* Chaque réalisation pourra présenter un titre, une description, une catégorie, une localisation, une période, un état (terminé/en cours), des photos et les prestations réalisées. 
* Les images avant/après seront utilisées si elles existent. 
* Le client doit confirmer qu'il est autorisé à publier les photos et références.

### 4.5 Demande de devis
* **Champs prévus :** nom complet, téléphone, e-mail facultatif, ville/commune, localisation du projet, service recherché, description, budget indicatif, date souhaitée de démarrage et informations complémentaires. Une pièce jointe simple (photo ou PDF) pourra être activée si le budget et l'hébergement le permettent.
* Après validation, la demande sera enregistrée avec un identifiant, une date, les coordonnées et un statut. Le visiteur verra un message de confirmation. L'équipe recevra une notification e-mail et pourra consulter la demande dans l'administration.
* **Message proposé :** *« Merci pour votre demande ! Votre projet a bien été transmis à Cameroun BTP Ongono. Notre équipe vous contactera dans les meilleurs délais. »* Le délai de rappel de 24 heures ne sera annoncé que si l'entreprise peut réellement le respecter.

### 4.6 Demande de visite de chantier
* Pour limiter les coûts et éviter les conflits de calendrier, la première version utilisera un formulaire de demande de visite plutôt qu'un agenda de réservation en temps réel. 
* Le visiteur indiquera ses coordonnées, l'adresse du chantier, la date et la plage horaire souhaitées ainsi que l'objet de la visite. L'entreprise confirmera, refusera ou proposera un autre créneau manuellement.

### 4.7 Contact
* Boutons d'appel direct, ouverture WhatsApp avec message prérempli, e-mail, adresse et lien vers une carte.
* La carte pourra être intégrée simplement ou remplacée par un lien externe pour réduire le poids et les coûts.

### 4.8 Témoignages et actualités
* Les témoignages et articles sont prévus comme contenus administrables simples. Ils pourront être activés au lancement si le client fournit des avis authentiques et des textes. À défaut, ils pourront être reportés sans bloquer la mise en ligne.

---

## 5. ESPACE D'ADMINISTRATION

Un espace protégé sera réservé aux personnes désignées par l'entreprise. Aucun compte public ou compte client ne sera créé.

* **Tableau de bord synthétique :** nouvelles demandes, demandes en cours, visites à traiter et contenus publiés.
* **Gestion des services :** ajouter, modifier, publier, masquer et supprimer.
* **Gestion des réalisations :** créer une fiche projet, charger des photos, modifier et publier.
* **Gestion des demandes :** consulter, rechercher, filtrer, changer le statut et ajouter une note interne.
* **Gestion des demandes de visite :** consulter et indiquer confirmé, refusé ou à reprogrammer.
* **Gestion des coordonnées et paramètres de contact.**
* **Gestion des témoignages et actualités** si ces modules sont activés.
* **Rôles minimaux recommandés :** administrateur principal et gestionnaire de contenu/commercial. Des permissions plus fines pourront être ajoutées si plusieurs personnes utilisent réellement le système.

---

## 6. PARCOURS UTILISATEURS

### 6.1 Visiteur
`Ouverture de la plateforme` $\rightarrow$ `Consultation de l'entreprise` $\rightarrow$ `Découverte des services et réalisations` $\rightarrow$ `Clic sur devis/contact` $\rightarrow$ `Saisie du formulaire` $\rightarrow$ `Confirmation à l'écran`

### 6.2 Équipe de l'entreprise
`Connexion à l'administration` $\rightarrow$ `Consultation des nouvelles demandes` $\rightarrow$ `Prise de contact avec le prospect` $\rightarrow$ `Mise à jour du statut` $\rightarrow$ `Suivi jusqu'à la clôture`

### 6.3 Demande de visite
`Le visiteur envoie une préférence de date et d'heure` $\rightarrow$ `L'équipe consulte la demande` $\rightarrow$ `Elle confirme ou propose une autre disponibilité` $\rightarrow$ `Le visiteur est informé par le canal disponible`

---

## 7. CHOIX TECHNIQUES ÉCONOMIQUES

### 7.1 Format de livraison
Une application web responsive sera développée. Elle fonctionnera dans un navigateur moderne et pourra être installée comme PWA lorsque l'appareil et le navigateur le permettent. Cela évite de développer et maintenir séparément une application Android et une application iOS.

### 7.2 Pas de comptes clients
Les visiteurs n'auront pas besoin de créer un compte, de choisir un mot de passe ou de se connecter. Les formulaires publics seront accessibles directement. L'authentification sera limitée à l'administration.

### 7.3 Architecture minimale recommandée
* **Frontend :** une seule application web responsive, avec composants réutilisables.
* **Backend :** API légère ou fonctions serveur adaptées aux formulaires et à l'administration.
* **Base de données :** PostgreSQL ou solution managée équivalente selon le coût réel.
* **Images :** stockage optimisé, formats web modernes et tailles adaptées aux écrans.
* **E-mail :** service SMTP ou fournisseur transactionnel avec configuration validée.
* **Hébergement :** offre simple adaptée au trafic initial, avec HTTPS et sauvegardes.

*Le choix final des technologies appartient à MC LIVE TECH après vérification des coûts, de la facilité de maintenance et des limites des offres gratuites ou économiques. Aucune offre gratuite ne sera considérée comme garantie permanente.*

### 7.4 Intégrations simples
* **WhatsApp :** lien direct `wa.me` avec message prérempli ; pas d'API WhatsApp Business payante dans la version initiale.
* **Téléphone :** lien `tel:` pour déclencher un appel depuis le mobile.
* **E-mail :** lien `mailto:` et notification serveur si la configuration est disponible.
* **Carte :** lien vers un service cartographique ou carte intégrée légère.

### 7.5 Mode hors connexion
La PWA pourra mettre en cache l'interface et certaines pages déjà consultées. Les formulaires ne seront considérés comme envoyés que lorsque le serveur aura confirmé leur réception. La soumission hors ligne avec synchronisation différée n'est pas incluse dans la version économique.

### 7.6 Performance
* Compression et redimensionnement des images.
* Chargement différé des galeries.
* Limitation des animations et bibliothèques inutiles.
* Pages légères adaptées aux connexions mobiles.
* Mise en cache des ressources statiques.

---

## 8. SÉCURITÉ ET DONNÉES PERSONNELLES

* HTTPS obligatoire en production.
* Mots de passe administrateur hachés et accès protégés.
* Validation des données côté serveur.
* Protection anti-spam et limitation des soumissions abusives.
* Contrôle du type et de la taille des fichiers envoyés.
* Accès aux demandes réservé aux utilisateurs autorisés.
* Sauvegardes de la base de données et procédure de restauration.
* Politique de confidentialité et durée de conservation à valider avec le client.

Les données collectées devront être limitées à ce qui est nécessaire au traitement des demandes. Le dispositif devra être vérifié au regard des règles camerounaises applicables à la protection des données personnelles.

---

## 9. RÉFÉRENCEMENT ET PARTAGE

* Titres et descriptions adaptés à chaque page.
* URLs lisibles pour les services et réalisations.
* Images avec textes alternatifs.
* Sitemap XML et fichier `robots.txt`.
* Métadonnées de partage sur les réseaux sociaux.
* Structure de page accessible et contenu rédigé avec les mots-clés pertinents.

*Le référencement technique sera préparé, mais aucun classement précis sur Google ne peut être garanti.*

---

## 10. DESIGN ET CONTENUS

* **Direction visuelle proposée :** bleu foncé, orange en accent, gris et blanc ; typographie sans empattement ; interface sobre et professionnelle.
* **Langue :** Le français sera la langue de lancement. Une version anglaise pourra être ajoutée ultérieurement.
* **Visuels :** Le client fournira de préférence des photographies authentiques. Les images d'illustration ne devront jamais être présentées comme des chantiers réellement exécutés par l'entreprise.

---

## 11. DONNÉES À GÉRER

| Donnée | Exemples de champs |
| :--- | :--- |
| **Administrateur** | Nom, e-mail, mot de passe haché, rôle, état du compte. |
| **Service** | Titre, catégorie, descriptions, photos, statut. |
| **Réalisation** | Titre, description, lieu, période, état, photos. |
| **Prospect** | Nom, téléphone, e-mail facultatif, ville. |
| **Demande de devis** | Service, localisation, description, budget, date souhaitée, statut. |
| **Demande de visite** | Prospect, adresse, date/plage souhaitée, motif, statut. |
| **Paramètres** | Téléphone, WhatsApp, e-mail, adresse, horaires, logo. |

---

## 12. TESTS ET CRITÈRES D'ACCEPTATION

* Les pages principales s'affichent correctement sur mobile et ordinateur.
* Les services et réalisations peuvent être consultés et partagés.
* Les formulaires valides sont enregistrés et les erreurs sont signalées clairement.
* Les demandes apparaissent dans l'administration.
* Les notifications configurées arrivent à l'adresse testée.
* Les liens téléphone et WhatsApp fonctionnent sur les appareils compatibles.
* Les demandes de visite peuvent être traitées manuellement.
* Un utilisateur non autorisé ne peut pas accéder aux demandes ni à l'administration.
* Les sauvegardes et la restauration sont vérifiées selon le dispositif retenu.

---

## 13. LIVRABLES

* Maquettes des pages principales.
* Plateforme web responsive / PWA légère.
* Espace d'administration sécurisé.
* Base de données et API/fonctions serveur nécessaires.
* Formulaire de devis et formulaire de demande de visite.
* Gestion des services et réalisations.
* Liens téléphone, WhatsApp, e-mail et carte.
* Configuration de base SEO et HTTPS.
* Tests, corrections et mise en production.
* Documentation d'administration et courte séance de prise en main.

---

## 14. PHASAGE ET ESTIMATION DU DÉLAI

| Phase | Travaux | Estimation |
| :--- | :--- | :--- |
| **1. Cadrage** | Validation des contenus, périmètre et parcours | 1-2 jours ouvrés |
| **2. Maquettes** | Structure et design des pages clés | 2-4 jours ouvrés |
| **3. Développement public** | Accueil, services, réalisations, contact | 4-7 jours ouvrés |
| **4. Formulaires et administration** | Devis, visites, gestion de contenu et demandes | 4-7 jours ouvrés |
| **5. Tests et livraison** | Corrections, configuration et mise en ligne | 2-3 jours ouvrés |

**Estimation globale indicative :** environ 13 à 23 jours ouvrés, hors attente de contenus, validations du client, achat du domaine et délais éventuels d'un fournisseur externe. Le délai réel sera fixé après validation du périmètre et disponibilité des éléments.

---

## 15. ESTIMATION BUDGÉTAIRE INDICATIVE

Les montants ci-dessous sont des fourchettes de cadrage en FCFA, et non un devis ferme. Ils supposent une première version simple, un seul site web responsive/PWA, aucun compte client, aucun paiement en ligne, aucun agenda synchronisé et un volume de contenu initial raisonnable.

| Poste | Fourchette indicative (FCFA) |
| :--- | :--- |
| Cadrage et conception UX/UI | 40 000 - 75 000 |
| Développement interface publique | 100 000 - 170 000 |
| Backend, base de données et formulaires | 75 000 - 130 000 |
| Administration légère | 65 000 - 110 000 |
| Tests, mise en ligne et documentation | 35 000 - 65 000 |
| **TOTAL INDICATIF DE RÉALISATION** | **315 000 - 550 000 FCFA** |

*Cette estimation devra être ajustée selon le nombre de pages réellement retenues, la quantité de contenus à intégrer, les exigences de gestion des fichiers, le niveau de finition graphique et les conditions de livraison.*

### 15.1 Frais externes à prévoir

| Élément | Estimation / remarque |
| :--- | :--- |
| **Nom de domaine** | Environ 8 000 - 20 000 FCFA/an selon extension et fournisseur. |
| **Hébergement** | Environ 0 - 60 000 FCFA/an au démarrage selon l'offre et les limites de trafic. |
| **E-mail professionnel** | Selon fournisseur ; une boîte ou un service transactionnel peut être payant. |
| **WhatsApp Business** | Lien direct gratuit ; API officielle et automatisations non incluses. |
| **Carte** | Lien externe possible sans coût d'intégration récurrent ; fournisseur à vérifier si carte intégrée. |
| **Maintenance** | À chiffrer séparément selon fréquence des mises à jour, sauvegardes et assistance. |

*Les offres gratuites peuvent comporter des limites, des interruptions, des quotas ou des conditions qui évoluent. Le client devra être informé des frais récurrents avant la mise en production.*

---

## 16. FONCTIONNALITÉS EXCLUES DE LA VERSION INITIALE

* Comptes clients, inscription et espace personnel.
* Application Android native ou application iOS native publiée sur les stores.
* Paiement en ligne et facturation.
* Agenda de réservation en temps réel avec synchronisation externe.
* Suivi de chantier et espace de suivi client.
* Gestion de stock, comptabilité, paie ou gestion de personnel.
* Signature électronique et gestion contractuelle.
* WhatsApp Business API et SMS automatisés.
* CRM avancé, marketplace ou portail partenaires.
* Synchronisation hors ligne des formulaires.

*Toute fonctionnalité supplémentaire fera l'objet d'une analyse, d'un chiffrage et d'une validation écrite avant réalisation.*

---

## 17. RESPONSABILITÉS DES PARTIES

### 17.1 MC LIVE TECH
* Cadrer les besoins et proposer les choix techniques.
* Concevoir et développer les fonctionnalités validées.
* Tester la plateforme et corriger les anomalies relevant du périmètre.
* Configurer le déploiement et fournir la documentation prévue.
* Former les personnes désignées à l'administration.

### 17.2 Cameroun BTP Ongono
* Fournir logo, textes, coordonnées et informations exactes.
* Fournir les photos et autorisations de publication.
* Valider les services, réalisations, horaires et zones d'intervention.
* Désigner un interlocuteur pour les validations.
* Fournir ou financer les accès au domaine, à l'hébergement et aux services externes retenus.
* Traiter les demandes commerciales reçues et maintenir les informations à jour.

---

## 18. POINTS À CONFIRMER AVANT DÉVELOPPEMENT

| Point | Information attendue |
| :--- | :--- |
| **Identité** | Logo, couleurs officielles et éventuelle charte graphique. |
| **Coordonnées** | Téléphone, WhatsApp Business, e-mail et adresse. |
| **Services** | Liste définitive, descriptions, photos et tarifs éventuels. |
| **Réalisations** | Photos authentiques, lieux, dates et autorisations. |
| **Équipe** | Noms, fonctions et photos publiables. |
| **Zones** | Villes et régions d'intervention. |
| **Visites** | Personne qui confirme les demandes et plages de disponibilité. |
| **Notifications** | Adresse e-mail réellement surveillée par l'entreprise. |
| **Domaine et hébergement** | Nom de domaine souhaité et responsable du paiement. |
| **Budget** | Validation de l'enveloppe et du mode de paiement. |

---

## 19. MAINTENANCE ET ÉVOLUTIONS

Une maintenance peut être proposée séparément pour les mises à jour techniques, la surveillance, les sauvegardes, la correction des anomalies et l'assistance. Les modalités, délais d'intervention et coûts devront figurer dans une offre distincte.

**Évolutions possibles :** espace client, suivi de chantier, devis PDF, signature électronique, paiement, application native, anglais, notifications automatisées et CRM avancé.

---

## 20. CONDITIONS DE VALIDATION

Le présent document définit le périmètre prévisionnel. Le budget et le calendrier définitifs seront arrêtés dans une proposition commerciale ou un contrat séparé. Le démarrage interviendra après validation du cahier des charges, accord sur le prix, définition des modalités de paiement et remise des éléments nécessaires.

Toute modification importante après validation pourra entraîner une révision du délai et du coût.

---

## 21. CONCLUSION

La première version de **Cameroun BTP Ongono** sera volontairement simple, légère et économique. Elle donnera la priorité à la présentation de l'entreprise, aux services, aux réalisations, aux demandes de devis et aux prises de contact. L'absence de comptes clients, de paiement en ligne et de calendrier automatisé permettra de réduire les coûts et de livrer plus rapidement, tout en couvrant les besoins commerciaux essentiels.

La plateforme sera conçue de manière évolutive afin que des fonctions supplémentaires puissent être ajoutées lorsque l'activité et le budget le justifieront.

---

## 22. VALIDATION

| POUR LE CLIENT | POUR LE PRESTATAIRE |
| :--- | :--- |
| **Cameroun BTP Ongono** | **MC LIVE TECH** |
| **Nom :** .......................................... | **Nom :** .......................................... |
| **Fonction :** ..................................... | **Fonction :** ..................................... |
| **Date :** .......................................... | **Date :** .......................................... |
| **Signature :** .................................... | **Signature :** .................................... |


---

_End of consolidated Project Book._
