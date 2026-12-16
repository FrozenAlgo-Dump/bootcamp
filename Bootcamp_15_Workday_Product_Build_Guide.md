# Bootcamp — 15-Workday Product Build Plan & Master Product Guide

**Planning window:** 15 December 2026 – 7 January 2027  
**Working days:** Monday–Thursday only (Friday, Saturday and Sunday are off)  
**Snooker prototype deadline:** Wednesday, 30 December 2026  
**Repository:** https://github.com/FrozenAlgo-Dump/bootcamp  
**Primary goal:** Build understandable, deployable products that solve real problems—not a collection of tutorial projects.

---

## 1. The strategy and what “done” means

There are 15 available working days in this schedule, but only **9 working days fall on or before 30 December**. Building ten complete products in that time would be unrealistic and would produce shallow demos. We will therefore limit the active sprint to:

1. **DataCheck** — the main functional MVP.
2. **LedgerLens** — a narrow invoice-processing workflow prototype.
3. **RecruitOps** — a narrow recruitment workflow prototype.
4. **Automatic Snooker Scorer** — the priority computer-vision prototype, with a working demonstration by 30 December.

The other product ideas remain a backlog, not commitments for this sprint: PracticeFlow, SupportPilot, ReviewPulse, StockPilot, CODGuard, AgencyPulse and FieldProof.

### Definition of done for this sprint

- DataCheck: a user can upload a CSV, inspect a data-quality report, preview supported cleaning actions and download a cleaned CSV.
- LedgerLens: a user can upload a sample invoice, see extracted fields (or a clearly labelled mock extraction if OCR integration is not ready), review/edit the fields and see validation warnings.
- RecruitOps: a user can create a vacancy, add a candidate, move the candidate through a simple pipeline and view a candidate detail page. CV extraction is optional for this sprint.
- Snooker: a camera can be opened, the table can be calibrated, balls can be detected/tracked in a controlled setup, and a detected pot can be reviewed and confirmed before the score changes. The scoring engine must support the agreed rules. Do not claim fully automatic referee-level foul detection.

These are demo-ready MVP/prototype outcomes, not production-certified commercial products. Every product must state its limitations honestly.

---

## 2. Calendar: 15 working days, with weekends off

Daily workload target: **3–4 focused hours**. Use two 75–90 minute build blocks with a proper break, plus 30–45 minutes for learning, testing and notes. Stop when the day's acceptance criteria are met; do not add features to fill time.

| Day | Date | Focus | End-of-day deliverable |
|---|---|---|---|
| 1 | Tue 15 Dec | DataCheck scope, repo setup, sample datasets, UI wireframe | Product spec, repo, upload/dashboard skeleton |
| 2 | Wed 16 Dec | DataCheck profiling engine | Missing values, duplicates, types and basic statistics report |
| 3 | Thu 17 Dec | DataCheck cleaning, tests and export | Preview supported fixes, download cleaned CSV; deployed or locally demoable |
| — | Fri 18–Sun 20 Dec | **OFF** | Rest |
| 4 | Mon 21 Dec | LedgerLens narrow workflow | Invoice upload screen, review form, data model and validation rules |
| 5 | Tue 22 Dec | RecruitOps narrow workflow | Vacancy/candidate CRUD and pipeline UI |
| 6 | Wed 23 Dec | Snooker technical spike | Camera permission test, table calibration prototype, written rule decisions |
| 7 | Thu 24 Dec | Snooker detection prototype | Detect table and ball candidates in a fixed camera setup; save test clips |
| — | Fri 25–Sun 27 Dec | **OFF** | Rest |
| 8 | Mon 28 Dec | Snooker tracking and pot-event detection | Track ball positions across frames; candidate pot events |
| 9 | Tue 29 Dec | Snooker scoring/rules engine and D-zone validation | Unit-tested scoring, foul penalty logic, cue-ball-in-D validation |
| 10 | Wed 30 Dec | Snooker integration and demo | End-to-end controlled demo, known-limitations list, recorded backup demo |
| — | Thu 31 Dec | Buffer / optional light review | No new features; only fix urgent demo blockers |
| — | Fri 1–Sun 3 Jan | **OFF** | Rest |
| 11 | Mon 4 Jan | Snooker reliability pass | Test varied lighting, camera angles and occlusions; log failure cases |
| 12 | Tue 5 Jan | DataCheck polish | Better empty/error states, edge-case tests, deployment and README |
| 13 | Wed 6 Jan | LedgerLens + RecruitOps polish | Working demo flows, validation, sample data and limitations documented |
| 14 | Thu 7 Jan | Portfolio/deployment pass | Live links where feasible, screenshots, architecture diagrams, setup guides |
| 15 | Fri 8 Jan | **Not a workday** | The 15th working day is Thu 7 Jan; no Friday work is scheduled |

**Calendar correction:** The 15th working day is **Thursday, 7 January 2027**. The table contains Days 1–10 before/at the snooker deadline and Days 11–15 after it. 31 December is a buffer day outside the numbered 15-workday sequence; use it only if needed, and keep the Friday–Sunday rest rule.

### Daily routine

1. 10 minutes — read yesterday's notes and choose one outcome.
2. 75–90 minutes — focused implementation.
3. 15 minutes — break.
4. 75–90 minutes — implementation and tests.
5. 30–45 minutes — learn one concept, write notes, commit code.
6. 5 minutes — record what works, what failed and the next step.

No more than **one main deliverable per day**. If behind, cut scope; do not remove tests or rest days.

---

## 3. Shared engineering rules for every product

### Standard stack

- Frontend: Next.js App Router, TypeScript, Tailwind CSS, shadcn/ui.
- Backend: Python + FastAPI.
- Validation: Pydantic.
- Database: PostgreSQL; SQLAlchemy ORM; Alembic migrations.
- Authentication: Supabase Auth when accounts are genuinely needed.
- File storage: Supabase Storage or another S3-compatible service for private uploads.
- Data/ML: pandas, NumPy, scikit-learn; PyTorch or Transformers only when the use case requires them.
- Tests: Pytest for backend; Playwright for important browser flows.
- Deployment: Vercel for Next.js; deploy FastAPI to a Python-capable host; managed PostgreSQL and object storage.
- Source control: Git and GitHub, using the separate `FrozenAlgo-Dump` account/repository for Bootcamp learning work.

Do not introduce Redis, Celery, Kubernetes, microservices, vector databases or agent frameworks unless a real requirement justifies them. Start with a modular monolith: one frontend, one API and one database.

### Architecture

`Browser / Next.js UI → FastAPI REST API → service/business logic → PostgreSQL`

For files: `Browser → FastAPI upload validation → private object storage → processing service → database metadata/results`.

Keep business rules out of UI components. The frontend displays results and collects user actions; the backend validates and performs the authoritative operation.

### Repository structure (suggested)

```text
product-name/
  frontend/
    app/
    components/
    lib/
  backend/
    app/
      main.py
      api/
      core/
      models/
      schemas/
      services/
    tests/
    requirements.txt
  docs/
    product-requirements.md
    architecture.md
    decisions.md
  sample-data/
  README.md
  .env.example
  .gitignore
```

Use a simpler structure if the product is small. Do not create empty folders just to match this template.

### Development workflow

1. Write the problem, target user and one primary user journey.
2. Define the smallest useful MVP and explicit out-of-scope features.
3. Sketch the screens and data flow before coding.
4. Create a Git branch for a feature; make small commits.
5. Implement one vertical slice end-to-end (UI → API → logic → database/result).
6. Add tests for the business logic and important failure cases.
7. Manually test the full user journey.
8. Deploy a working version and verify it from a fresh browser/session.
9. Update README, screenshots, known limitations and setup instructions.

### AI-assisted learning rules

AI may explain concepts, review code, suggest tests, generate repetitive boilerplate and help debug. It must not become a black box that writes an entire product the user cannot explain.

For every important function, be able to explain:
- What problem it solves.
- Its inputs, outputs and side effects.
- How it handles invalid or missing data.
- Why this approach was chosen.
- How it is tested and what it cannot handle.

Before accepting AI-generated code: read it, run it, test normal and failure cases, and ask for an explanation of unfamiliar lines. Never paste secrets, API keys or private customer documents into prompts.

---

## 4. Product 1 — DataCheck (main functional MVP)

### Product purpose

**One-line pitch:** Turn unreliable CSV spreadsheets into clean, validated datasets with a clear report of what was wrong and what was changed.

**Target users:** Small businesses, operations teams, analysts and accounting/bookkeeping teams that regularly work with CSV exports.

**Problem:** Spreadsheet data may contain missing values, duplicate rows, inconsistent data types, malformed dates, inconsistent categories and suspicious values. Users need to understand issues before changing the data.

### Primary user journey

1. User opens the app and uploads a CSV.
2. Backend validates file type and size and reads the dataset safely.
3. App displays a profile: row/column count, column types, missing values, duplicate rows and basic numeric/category summaries.
4. User chooses supported cleaning actions.
5. App displays a before/after preview and change summary.
6. User downloads the cleaned CSV and a quality report.

### MVP requirements

**Must have**
- CSV upload with clear file-size and encoding errors.
- Dataset preview with pagination or row limit.
- Column-level type and missing-value profile.
- Duplicate-row detection.
- Basic numeric summary and category counts.
- Explicit cleaning options: remove exact duplicate rows; fill missing numeric values with a selected strategy; fill missing categorical values with a selected value; drop selected rows/columns only after confirmation.
- Before/after preview.
- Download cleaned CSV.
- Summary of rows changed, rows removed and values filled.
- Tests for empty files, malformed CSV, all-null columns, duplicates and mixed data.

**Should have later**
- XLSX support, reusable cleaning rules, outlier detection, schema validation, saved projects, user accounts and audit history.

**Out of scope for this sprint**
- Automatic destructive cleaning without user approval.
- Complex enterprise data governance.
- AI-generated transformations that run without preview.

### Core logic

Use pandas for deterministic profiling and cleaning. Keep each operation as a separate, testable function. The original uploaded file must remain unchanged; create a new processed output. Store metadata and processing summaries, not unnecessary copies of sensitive data.

### Acceptance criteria

- A sample CSV uploads successfully.
- The profile values match independently checked pandas results.
- The user can preview a cleaning operation before applying it.
- The downloaded CSV contains the selected changes and no unrequested changes.
- Invalid uploads show helpful errors rather than a server crash.
- Tests pass and README explains supported formats and limitations.

### Deployment

- Next.js frontend on Vercel.
- FastAPI backend on a Python host.
- Use environment variables for API base URL, database URL and storage credentials.
- Configure CORS for the production frontend origin only.
- Enforce upload size/type limits; never trust the filename alone.
- If using temporary local files, delete them after processing. For production, use private object storage and signed access where appropriate.
- Add a clear privacy notice and delete uploaded data according to a documented retention policy.

---

## 5. Product 2 — LedgerLens (narrow invoice workflow prototype)

### Product purpose

**One-line pitch:** Help small finance teams extract and check invoice information before it is entered into their accounting workflow.

**Target users:** Small accounting practices, bookkeepers and finance administrators.

**Problem:** Manual invoice entry takes time and errors can occur in dates, totals, tax values, vendor names and duplicate invoices.

### Primary user journey

1. User uploads a sample PDF or image invoice.
2. App displays the uploaded document and an invoice review form.
3. Extraction service proposes vendor, invoice number, date, currency, subtotal, tax and total.
4. User checks and edits the extracted values.
5. Validation rules flag missing fields, duplicate invoice numbers and arithmetic mismatches.
6. User confirms the record and exports a CSV.

### MVP requirements

**Must have for prototype**
- Invoice upload screen for PDF/image files.
- Invoice record model and review/edit form.
- Fields: vendor, invoice number, invoice date, due date (optional), currency, subtotal, tax, total.
- Deterministic validation: required fields, date validity, duplicate key check and subtotal + tax vs total tolerance.
- Statuses: Uploaded, Needs review, Confirmed.
- CSV export of confirmed records.
- Sample invoices that contain no real personal or confidential customer information.

**Optional if time allows**
- OCR/document extraction integration. If unavailable, use a clearly labelled sample/mock extraction path; never pretend mock values came from OCR.
- Line-item extraction and accounting software integrations.

**Out of scope**
- Autonomous payments, tax filing, bank access or automatic posting into a live ledger.
- Claiming legal/accounting compliance without validation by a qualified professional.

### Acceptance criteria

- User can upload and view a sample invoice.
- All extracted/proposed fields remain editable.
- Validation warnings are understandable and do not silently alter data.
- Confirmed records export accurately.
- The interface clearly distinguishes extracted, manually edited and confirmed values.

### Deployment and security

Use private file storage, file-size limits, content-type checks and access controls. Invoice documents can contain sensitive financial and personal information. Do not use real customer invoices in a public demo. Keep secrets in environment variables and do not log full invoice contents.

---

## 6. Product 3 — RecruitOps (narrow recruitment workflow prototype)

### Product purpose

**One-line pitch:** Give small recruitment teams a simple place to track vacancies, candidates and interview progress without losing follow-ups.

**Target users:** Small recruitment agencies and internal hiring teams.

**Problem:** Candidate details, vacancy status, interview notes and next steps can become scattered across spreadsheets, email and chat.

### Primary user journey

1. Recruiter creates a vacancy.
2. Recruiter adds a candidate and links them to the vacancy.
3. Candidate appears in a pipeline: Applied → Screening → Interview → Offer → Hired / Rejected.
4. Recruiter opens a candidate record, adds a note and sets a next action.
5. Dashboard shows counts by stage and overdue follow-ups.

### MVP requirements

**Must have**
- Create, view, edit and archive vacancies.
- Create and edit candidate records.
- Link candidates to vacancies.
- Pipeline stages with controlled transitions.
- Candidate detail page with notes and next-action date.
- Basic dashboard counts by stage.
- Search by candidate name or vacancy title.
- Sample/fake candidate data only.

**Optional later**
- CV parsing, interview scheduling, email/calendar integration, reminders and reporting.
- AI may extract structured CV details or summarise notes, but a human must review them.

**Out of scope**
- Automated candidate rejection or opaque candidate ranking.
- Inferring protected characteristics or making employment decisions with AI.
- Sending real candidate messages without user review.

### Acceptance criteria

- A recruiter can create a vacancy and candidate and move the candidate through the pipeline.
- Refreshing the page does not lose saved records.
- Stage counts reflect the database.
- Notes and next-action dates are visible on the candidate page.
- The demo uses synthetic candidate information.

### Deployment and privacy

Recruitment data is personal data. Use authentication and role-based access before real use, minimise stored information, define retention/deletion, and never put real CVs into a public demo. AI-generated summaries must be reviewed by a recruiter and must not become automatic hiring decisions.

---

## 7. Product 4 — Automatic Snooker Scorer (deadline-critical computer-vision prototype)

### Product vision

A user opens the app, grants camera permission and points the camera at a snooker table. The app identifies the table and balls, tracks ball movement, detects likely pots, updates the score, recognises selected foul conditions, and tells the player when the cue ball must be played from within the D.

**Important product truth:** This is a difficult computer-vision system. A single camera can lose sight of balls because of occlusion, reflections, shadows, camera movement and balls overlapping. Some fouls cannot reliably be inferred from a normal video feed. The first milestone is a controlled prototype with user confirmation—not an infallible automated referee.

### Product goals

- Reduce manual scorekeeping during a game.
- Show current scores, break and remaining ball sequence.
- Detect likely pot events from ball movement.
- Support cue-ball-in-hand / D placement guidance when the cue ball is in hand.
- Explain detected fouls and penalty points.
- Let a player correct a mistaken detection and preserve a visible event history.

### Rules decision required before coding

The language in the request mixes snooker and pool terminology. The D is used in snooker; “ball in hand” is often used in pool. For this product, use **standard snooker rules** as the initial ruleset unless the user explicitly chooses a different variant. Write the rules in a separate rules module so they can be changed.

Under standard snooker rules, when the cue ball is in-hand it must be played from within the D. A foul awards penalty points to the opponent; the minimum penalty is 4 and the penalty depends on the relevant ball values/rule. The exact rules engine must be checked against an authoritative current rulebook before claiming official compliance.

### MVP scope by 30 December

**Must have**
- Camera permission request and live video preview in a supported browser/device.
- Manual table calibration: identify the four table corners or table boundary.
- Detect candidate ball locations in a fixed, controlled camera setup.
- Distinguish cue ball from object balls where possible; show confidence/uncertain state.
- Track ball positions across frames sufficiently to detect movement and a likely pot (ball disappears from the playing area after motion).
- Do not change the score immediately on uncertain detection. Present a “Confirm pot” event for user confirmation.
- Snooker score panel: two players, current scores, break/turn, red/colour sequence state.
- Rules engine separated from computer vision.
- Cue-ball-in-hand state and D-zone overlay; warn when the cue ball is placed outside the D.
- Foul event entry and penalty calculation for supported rule conditions.
- Manual undo/correction and event history.
- Demo using a fixed camera, a stable table, controlled lighting and a short recorded test clip.

**Supported observable fouls for early prototype**
- Cue ball detected in a pocket / leaving the table area.
- Object ball leaving the table area, if detection is reliable.
- Cue ball placed outside the D while the app is in cue-ball-in-hand state.
- User-entered foul with selectable reason and penalty calculation.

**Not reliably automatic in the first prototype**
- Determining which ball was contacted first in every shot.
- Push shots, double hits, touching-ball situations and all cue-tip/contact infractions.
- Whether a player legally hit the correct ball first when balls overlap or the camera view is blocked.
- Referee-level detection of every foul or miss.
- Accurate detection under arbitrary camera angles, lighting, table cloths and phone cameras.

For unsupported fouls, the app must ask the player to enter/confirm the foul rather than invent a decision.

### Technical architecture

- Frontend: Next.js/TypeScript for camera access, calibration UI, overlays, score panel and event confirmation.
- Computer vision service: Python + OpenCV initially; evaluate a trained object detector only after collecting representative, labelled footage.
- Backend: FastAPI for sessions, event history and rules-engine endpoints if persistence/multi-device sync is needed.
- Rules engine: pure Python module with unit tests; it receives confirmed events and returns updated state.
- Storage: save session metadata and optional clips only with explicit user consent. Avoid uploading video by default.
- Real-time processing: begin with local browser capture and controlled frame sampling; do not add streaming infrastructure until necessary.

### Vision pipeline (incremental)

1. Camera: request permission, select camera, show preview and handle denial.
2. Calibration: user marks table corners; map image coordinates to a normalised table coordinate system.
3. Detection: detect ball candidates using colour/shape methods in a controlled setup; measure precision/recall on sample frames.
4. Tracking: associate detections between frames and estimate motion.
5. Event detection: identify likely pot when a tracked ball moves toward a pocket and disappears from the playable region for a defined interval.
6. Confirmation: display event, ball identity and confidence; user confirms or rejects.
7. Rules: apply confirmed event to the game state.
8. Feedback: display score, turn, next legal ball, D placement status and event history.

Do not build a large deep-learning model before testing a simple OpenCV baseline. Record where the baseline fails, then decide whether a labelled dataset and object detector are justified.

### Snooker rules-engine data model

Represent game state explicitly:
- players and scores;
- current player;
- phase (reds remaining / colours clearance);
- reds remaining;
- next legal ball type/value;
- current break;
- cue-ball state (in play / in hand);
- event history;
- game-over state.

Represent events explicitly:
- red potted;
- colour potted;
- cue ball potted;
- ball off table;
- foul entered/confirmed;
- cue ball placed;
- undo event.

The rules engine must be deterministic and independent from camera code. A camera detection is only a proposed event; a confirmed event is what changes the score.

### D-zone validation

- Calibrate table geometry and define the D boundary in table coordinates.
- When cue ball is in-hand, detect or let the user tap the cue-ball centre.
- Determine whether the centre lies inside the calibrated D region.
- Show “Inside D” or “Outside D — reposition cue ball”.
- Account for calibration error: display a warning/uncertain state near the boundary instead of issuing a confident foul.
- Do not call a foul solely from a noisy detection. Require a stable, confirmed placement or manual confirmation.

### Acceptance criteria for 30 December

- Camera opens on the chosen test device after permission is granted.
- User can calibrate the table and see a stable overlay.
- App detects candidate ball positions in a controlled test scene.
- A test pot creates a candidate event and asks for confirmation.
- Confirmed events update the score correctly in unit-tested scenarios.
- Cue-ball-in-hand mode shows the D and identifies clearly inside/outside placements in the calibrated test setup.
- User can undo a mistaken event.
- Demo video and known-limitations document are saved.
- The app is described as a prototype, not an official automatic referee.

### Test plan

Test at minimum:
- bright and dim lighting;
- camera fixed vs slight movement;
- ball stationary vs moving;
- ball partly occluded;
- cue ball near D boundary;
- cue ball entering a pocket;
- ball disappearing due to occlusion (must not instantly count as a pot);
- undo after a confirmed event;
- scoring sequences: red then colour, foul penalty, final colours.

Keep a small labelled set of test frames/clips and record false positives and false negatives. Report actual results rather than claiming “high accuracy” without measurements.

### Deployment constraints

Camera access generally requires HTTPS in deployed browser contexts (localhost is normally treated as secure for development). Request permission only after the user presses a clear “Enable camera” button. Explain why the camera is needed and provide a manual/demo mode if permission is denied.

A Vercel-hosted Next.js frontend can serve the UI, but long-running video processing should not be assumed to work inside ordinary serverless request handlers. Start with client-side capture and controlled frame processing or a dedicated persistent Python service if needed. Test on the actual target phone/browser before the deadline.

---

## 8. Backlog: ideas not included in this sprint

These are future product candidates, not simultaneous commitments:

- **PracticeFlow:** client portal, document checklist and deadline workflow for accounting practices.
- **SupportPilot:** customer-support workspace with answers grounded in company knowledge.
- **ReviewPulse:** review/returns analysis and recurring complaint themes.
- **StockPilot:** inventory monitoring and demand forecasting.
- **CODGuard:** COD order verification and failed-delivery triage for e-commerce sellers.
- **AgencyPulse:** marketing campaign reporting and client-ready insights.
- **FieldProof:** inspection reports, maintenance work orders and recurring fault tracking.

Before selecting any backlog product, interview at least 3–5 people in the target role, ask about their current workflow and pain, and seek a pilot user. Do not treat an idea as validated just because it sounds useful.

---

## 9. Quality, security and deployment checklist

### Before every demo
- [ ] Fresh install/setup works from README.
- [ ] `.env.example` lists required variables without real secrets.
- [ ] No API keys, passwords or private customer data committed.
- [ ] Main user journey works from a clean browser session.
- [ ] Loading, empty, success and error states exist.
- [ ] Backend validates every input; frontend validation is not the only protection.
- [ ] Database migrations run on a clean database.
- [ ] Tests cover business logic and important edge cases.
- [ ] Sample data is synthetic or licensed for use.
- [ ] Known limitations are written down.

### Production-readiness items (not all required for a prototype)
- Authentication and role-based access.
- HTTPS and secure cookie/session configuration.
- Rate limiting and upload limits.
- Private storage and access controls.
- Data retention and deletion process.
- Backups and restore test.
- Error monitoring and structured logs without sensitive payloads.
- Database migrations and rollback plan.
- Accessibility and responsive design.
- Privacy notice and terms appropriate to the product and jurisdiction.

### Deployment sequence
1. Run backend tests locally.
2. Run frontend lint/type checks and browser tests.
3. Deploy database and apply migrations.
4. Configure backend environment variables and CORS.
5. Deploy FastAPI and test `/health`.
6. Configure frontend API URL and deploy Next.js to Vercel.
7. Test the deployed frontend against the deployed API.
8. Test upload, persistence, download and permissions in production.
9. Add live URL, screenshots, setup instructions and limitations to README.

Never commit `.env` files. Keep separate development and production credentials.

---

## 10. How to use AI on this Bootcamp

Use AI as a tutor, reviewer and pair programmer—not as a substitute for understanding.

**Good uses**
- Explain a concept with a small example.
- Review a function and point out edge cases.
- Suggest test cases.
- Explain an error message.
- Generate repetitive UI scaffolding after requirements are clear.
- Review security and deployment checklists.

**Bad uses**
- Ask for an entire SaaS app and paste it without reading.
- Accept an AI-generated ML model without a baseline or evaluation.
- Claim a vision system detects fouls it cannot observe.
- Let AI invent product requirements or customer validation.
- Put secrets or real customer data into prompts.

### Product defence questions

For each product, be able to answer:
1. Who has the problem and what do they do today?
2. What is the main user journey?
3. Where does each important piece of data come from and where does it go?
4. Why did we choose this stack and architecture?
5. What does the main business logic do?
6. What tests prove it works?
7. What are the known failure modes and limitations?
8. What would be the next feature, and why?

For ML/computer vision, also explain the dataset, labels, train/test separation (if training), baseline, precision/recall or other relevant metrics, false positives/negatives and generalisation limits.

---

## 11. Daily progress log template

Copy this section into a daily note:

**Date / Day:**  
**Today's single deliverable:**  
**What I built:**  
**What I learned:**  
**Tests run and results:**  
**What failed / why:**  
**What I can now explain without AI:**  
**Commit / branch:**  
**Next smallest step:**  

---

## 12. Final priority rules

1. The snooker demo deadline is 30 December; start its technical spike on 23 December, not after the other products are “finished”.
2. DataCheck is the only non-snooker product receiving a complete functional MVP during the first three workdays.
3. LedgerLens and RecruitOps are intentionally narrow prototypes during this sprint.
4. Do not start all ten product ideas.
5. A working, tested, honestly described small product is better than a large unfinished feature list.
6. If behind schedule, cut optional features, not tests, security basics or rest days.
7. After 30 December, improve reliability and deployment before adding more products.
