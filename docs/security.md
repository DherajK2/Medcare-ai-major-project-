# Security & Data Protection

## 1. Authentication & Token Handling

- **Supabase Auth**: Users authenticate via email/password against Supabase Auth (`/api/auth/login`, `/api/auth/register`), receiving a signed JWT access token.
- **Backend Verification**: Protected FastAPI routes depend on `get_current_active_user` (`backend/app/core/dependencies.py`), which validates bearer tokens against Supabase Auth/JWT configuration and verifies the user record is active.
- **No Secrets in Frontend**: Only public `VITE_SUPABASE_ANON_KEY`, `VITE_SUPABASE_URL`, and `VITE_API_URL` are exposed to the browser. AI keys (`GEMINI_API_KEY`, `PINECONE_API_KEY`, `SARVAM_SAMVAAD_API_KEY`), `SUPABASE_SERVICE_ROLE_KEY`, and `DATABASE_URL` remain strictly server-side.

---

## 2. Patient Isolation & Row-Level Security (RLS)

Data access is isolated per patient at both the application layer and PostgreSQL database layer (`supabase/migrations/002_rls_policies.sql`):

- **RLS Enabled**: Enabled across all core tables (`users`, `profiles`, `patients`, `family_relationships`, `medical_documents`, `document_chunks`, `health_records`, `health_metrics`, `medications`, `medication_schedules`, `medication_adherence`, `doctors`, `emergency_contacts`, `appointments`, `alerts`, `notification_events`, `conversations`, `conversation_messages`, `safety_events`, `audit_logs`).
- **`user_can_access_patient(UUID)`**: PostgreSQL `SECURITY DEFINER` function checks whether `auth.uid()` has an authorized row in `family_relationships` for the target patient.
- **Role-Based Permissions**:
  - `owner`: Full control including patient updates and caregiver invitations.
  - `caregiver`: Can manage medications, upload records, and receive alerts.
  - `viewer`: Read-only access to permitted patient records.
- **Vector Chunks**: `document_chunks` is not directly queryable by end users and is restricted to backend service orchestration.

---

## 3. API & Infrastructure Controls

- **Rate Limiting**: Configured via `slowapi` (`RATE_LIMIT_AUTH=10/minute`, `RATE_LIMIT_AI=30/minute`).
- **Production Hardening**: When `DEBUG=false`, OpenAPI schema endpoints (`/api/docs`, `/api/redoc`, `/api/openapi.json`) are disabled and the global exception handler returns sanitized `500 Internal server error` responses without leaking stack traces.
- **Git Hygiene**: `.gitignore` excludes `.env`, `.env.*`, `backend/.env`, `frontend/.env`, and local SQLite files (`*.db`, `sarvam_calls.db`).

---

## 4. Audit Logging & Clinical Safety

- **Audit Trail (`audit_logs`)**: Tracks user actions (`audit_service.py`) and is readable only for a user's own entries (`user_id = auth.uid()`).
- **Notification Audit (`notification_events`)**: Records provider, recipient, status (`sent`, `delivered`, `failed`), and error payloads for every emergency/alert dispatch.
- **Safety Events (`safety_events`)**: Logs detected distress assessments and emergency escalations for caregiver visibility.
