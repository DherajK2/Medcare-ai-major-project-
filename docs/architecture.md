# Architecture Documentation

## System Architecture

MedCare AI follows a three-tier, service-oriented architecture designed for strict patient data isolation, swappable external providers, and real-time emergency escalation.

```text
Client Browser (React 18 + Vite + TypeScript + Three.js + Leaflet)
   │
   │  HTTPS REST + Bearer JWT
   ▼
FastAPI Application (backend/app/main.py)
   ├── API Layer (backend/app/api/routes/*)           ── 17 domain routers
   ├── Security & Deps (backend/app/core/)            ── JWT verification, token cache, RBAC
   ├── Safety Guard (safety_service.py)               ── Deterministic red-flag triage
   ├── Domain Services (backend/app/services/)        ── Gemini, Sarvam, RAG, Monitoring, Messaging
   ├── Provider Layer (backend/app/providers/)        ── Swappable OCR, STT, TTS, Maps, Embeddings
   └── Background Workers (APScheduler)               ── Medication & monitoring schedules
   │
   ├──► Supabase PostgreSQL (SQLAlchemy Async + RLS)
   ├──► Supabase Storage (Encrypted medical PDFs/images)
   ├──► Pinecone Vector DB (768-dim document chunk embeddings)
   └──► External APIs (Gemini, OpenRouter, Groq, Sarvam Samvaad, Resend/SMTP, Twilio, OSM)
```

### Layer Breakdown

1. **Presentation Layer (`frontend/`)**:
   - **Pages (`frontend/src/pages/`)**: Public landing & preview visualizer (`/`, `/visualise`), authentication (`/login`, `/register`, `/reset-password`), and protected patient/caregiver portal (`/app/*`) including Dashboard, Patients, Family, Documents, Health Vitals, AI Chat, Medications, Alerts, Doctors, Emergency SOS, Map, Menstrual Tracker, Report Analyzer, and Settings.
   - **State Management**: Zustand (`authStore.ts`) manages session state and token caching, while `App.tsx` runs a periodic `/health` ping to minimize cold-start latency on cloud deployments.
   - **3D & Mapping Visualization**: `three` powers the 3D Human Atlas & cellular organ biomarker mapping (`components/anatomy/`), while `leaflet` / `react-leaflet` render nearby hospitals, clinics, pharmacies, and blood banks.

2. **API & Orchestration Layer (`backend/app/api/routes/`)**:
   - Exposes 17 routers under `/api/*` plus `/health` and `/healthz`.
   - Enforces authentication via `get_current_active_user` and patient-level access via `family_relationships`.

3. **Service & Worker Layer (`backend/app/services/`, `backend/app/workers/`)**:
   - **AI & RAG**: `gemini_service.py`, `rag_service.py`, `embedding_service.py`, and `conversation_service.py` extract clinical context from uploaded reports and answer grounded queries.
   - **Clinical Monitoring**: `monitoring_service.py` and `trend_service.py` evaluate vitals against clinical thresholds and generate `HIGH` / `CRITICAL` alerts.
   - **Emergency & Telephony**: `emergency_calling_service.py` and `sarvam_service.py` orchestrate outbound Sarvam Samvaad AI voice calls (emergency dispatch & blood bank availability checks), poll call analytics/transcripts, and fall back gracefully when telephony credentials are unavailable.
   - **Multi-Channel Dispatch**: `alert_messaging_service.py` fans out alerts across Email (Resend, Brevo, SendGrid, SMTP), WhatsApp, SMS (Twilio), and Push notifications (`push_notification_service.py`).
   - **Schedulers**: `scheduler.py` and `scheduler_service.py` run background reminder and health-check jobs via APScheduler.

4. **Data & Storage Layer (`backend/app/models/`, `supabase/migrations/`)**:
   - **PostgreSQL + Asyncpg**: Relational storage for users, profiles, patients, family relationships, documents, health records/metrics, medications/adherence, menstrual logs, alerts, safety events, and audit logs.
   - **Pinecone**: Stores vector embeddings (`768` dimensions) of chunked medical documents for semantic retrieval.

---

## Provider Abstraction Pattern

External integrations are decoupled behind abstract base classes inside `backend/app/providers/`:

| Domain | Base Interface | Implementations | Configuration Key |
| :--- | :--- | :--- | :--- |
| **OCR** | `providers/ocr/base.py` | `tesseract_provider.py`, `paddle_provider.py` | `OCR_PROVIDER` |
| **Speech-to-Text** | `providers/stt/base.py` | `whisper_provider.py` (+ Sarvam STT in `sarvam_service.py`) | `STT_PROVIDER` |
| **Text-to-Speech** | `providers/tts/base.py` | `browser_provider.py` (+ Sarvam TTS in `sarvam_service.py`) | — |
| **Embeddings** | `providers/embeddings/base.py` | `gemini_provider.py` | `GEMINI_API_KEY` |
| **Maps** | `providers/maps/base.py` | `osm_provider.py` (OpenStreetMap) | — |
| **Notifications** | `providers/notifications/base.py` | `email_provider.py`, `sms_provider.py`, `console_provider.py` | `EMAIL_PROVIDER`, `SMS_PROVIDER`, `PUSH_PROVIDER` |

### Adding a New Provider

1. Create a new module in the relevant `backend/app/providers/<domain>/` directory subclassing the domain's `base.py` abstract class.
2. Implement all required async methods defined by the base interface.
3. Register the provider key in `backend/app/providers/<domain>/__init__.py` and wire any new environment settings in `backend/app/core/config.py`.

---

## AI Safety Boundaries

`backend/app/services/safety_service.py` implements a deterministic pre-check before generative responses are returned:

- **Multilingual Distress & Red-Flag Detection**: Scans incoming messages across English, Kannada, and Hindi (`DISTRESS_PATTERNS`) for life-threatening symptoms (e.g., chest pain, severe breathing difficulty, fainting/unconsciousness, stroke, arterial bleeding, immediate physical danger) and classifies severity (`NONE`, `CONCERN`, `MODERATE`, `HIGH`, `IMMEDIATE`).
- **Context Filtering**: Distinguishes routine or menstrual health queries (`is_menstrual_or_routine_query`) from acute trauma while preserving multi-turn emergency follow-ups (`is_safety_continuation`).
- **What the AI Does**:
  - Summarizes uploaded medical reports and explains lab biomarkers in accessible language.
  - Retrieves cited snippets from the patient's own records via RAG.
  - Escalates `HIGH`/`IMMEDIATE` red flags to emergency instructions (`112`, `108`, `1066`), family notifications, and automated dossier/voice dispatch.
- **What the AI Does NOT Do**:
  - Does not provide definitive medical diagnoses or replace a licensed physician.
  - Does not prescribe or alter medication dosages autonomously.
  - Does not suppress or delay emergency escalation when immediate distress signals are detected.

---

## Security Model

- **Authentication**: Supabase Auth issues JWT access tokens; the backend validates tokens in `backend/app/core/dependencies.py`.
- **Authorization**: Every patient-scoped endpoint checks `family_relationships` membership and role permissions (`owner`, `caregiver`, `viewer`).
- **Database Enforcement**: PostgreSQL Row-Level Security (`supabase/migrations/002_rls_policies.sql`) enforces `user_can_access_patient(patient_id)` across patient, document, health, medication, alert, and safety tables, while keeping `document_chunks` restricted to backend service access.
- **Auditability**: Sensitive operations and safety escalations are recorded in `audit_logs` and `safety_events`.
