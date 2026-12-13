# API Documentation

Base URL (local): `http://localhost:8000`  
Interactive OpenAPI docs (`/api/docs` and `/api/redoc`) are enabled automatically when `DEBUG=true`.

Most `/api/*` endpoints require a Bearer JWT token (`Authorization: Bearer <access_token>`) obtained from `/api/auth/login`.

---

## System Health

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/` | Basic service metadata (`status`, `app`, `version`, `environment`) |
| `GET` | `/health` | Health check endpoint (also mounted at `/healthz` and `/api/health`) |

---

## The 17 API Domains

### 1. Authentication (`/api/auth`)
- `POST /api/auth/login` — Authenticate with email/password via Supabase Auth and return `access_token`.
- `POST /api/auth/register` — Register a new user account.
- `GET /api/auth/me` — Return the authenticated user's profile.

### 2. Patients (`/api/patients`)
- `GET /api/patients` — List all patients accessible to the authenticated user.
- `POST /api/patients` — Create a new patient profile (automatically links creator as `owner`).
- `GET /api/patients/{patient_id}` — Fetch details for a specific patient.
- `PUT /api/patients/{patient_id}` — Update patient details.
- `DELETE /api/patients/{patient_id}` — Delete a patient record.

### 3. Health Records & Trends (`/api/health`)
- `POST /api/health/records` — Log a new vital sign or health record (blood pressure, SpO2, heart rate, glucose, temperature, etc.).
- `GET /api/health/records/{patient_id}` — Retrieve historical health records for a patient.
- `GET /api/health/trends/{patient_id}/{metric_type}` — Get analyzed trend series for a specific metric.

### 4. Medical Documents & Report Analyzer (`/api/documents`)
- `POST /api/documents/upload` — Upload a PDF or medical image; runs OCR/Gemini extraction, biomarker parsing, and Pinecone vector indexing.
- `POST /api/documents/{document_id}/reassign` — Reassign a document to another patient profile.
- `GET /api/documents/detail/{document_id}` — Retrieve extracted text, biomarkers, and metadata for one document.
- `GET /api/documents/{patient_id}` — List all documents for a patient.
- `DELETE /api/documents/{document_id}` — Delete a document and its indexed chunks.

### 5. Medications (`/api/medications`)
- `GET /api/medications/{patient_id}` — List active and past medications for a patient.
- `POST /api/medications` — Add a medication and schedule.
- `POST /api/medications/batch` — Batch-add extracted medications (e.g., from a prescription scan).
- `DELETE /api/medications/{medication_id}` — Remove a medication.

### 6. Alerts (`/api/alerts`)
- `GET /api/alerts/{patient_id}` — List generated health/safety alerts for a patient.
- `POST /api/alerts` — Create an alert manually.
- `PATCH /api/alerts/{alert_id}/read` — Mark an alert as read.
- `PATCH /api/alerts/{alert_id}/dismiss` — Dismiss an alert.

### 7. Family & Caregivers (`/api/family`)
- `GET /api/family/{patient_id}` — List linked family members and caregivers for a patient.
- `POST /api/family` — Invite or link a caregiver/family member with role permissions.
- `DELETE /api/family/{item_id}` — Remove a family relationship link.

### 8. Doctors (`/api/doctors`)
- `GET /api/doctors/{patient_id}` — List saved physicians and specialists for a patient.
- `POST /api/doctors` — Add an attending doctor.
- `DELETE /api/doctors/{doctor_id}` — Delete a doctor entry.

### 9. Emergency Contacts (`/api/emergency-contacts`)
- `GET /api/emergency-contacts/{patient_id}` — List prioritized emergency contacts.
- `POST /api/emergency-contacts` — Add a new emergency contact.
- `DELETE /api/emergency-contacts/{contact_id}` — Delete an emergency contact.

### 10. AI Conversations & RAG (`/api/conversations`)
- `POST /api/conversations` (and `/api/conversations/message`) — Send a patient-contextual chat message; runs safety screening, Pinecone RAG retrieval, and Gemini response generation with citations.

### 11. Clinical Safety & Emergency Dispatch (`/api/safety`)
- `POST /api/safety/assess` — Run safety severity evaluation on a message or symptom text.
- `POST /api/safety/emergency-dossier` — Generate a structured clinical emergency dossier (allergies, meds, recent vitals, location, doctor).
- `POST /api/safety/dispatch-call` — Dispatch emergency calling workflow.
- `POST /api/safety/dispatch-whatsapp` — Send emergency alert dossier via WhatsApp.
- `POST /api/safety/dispatch-email` — Email formatted emergency dossier to contacts/doctors/caregivers.

### 12. Healthcare Maps (`/api/maps`)
- `GET /api/maps/nearby` — Query nearby hospitals, clinics, pharmacies, or blood banks via OpenStreetMap.

### 13. Voice STT / TTS (`/api/voice`)
- `POST /api/voice/tts` — Convert text to speech audio (multilingual support via Sarvam AI / fallback).
- `POST /api/voice/stt` — Transcribe uploaded audio to text.

### 14. Medication & Scheduled Notifications (`/api/notifications`)
- `POST /api/notifications/whatsapp-medication-reminder` — Send a medication reminder via WhatsApp.
- `POST /api/notifications/trigger-now/{patient_id}` — Trigger immediate reminder dispatch for a patient.

### 15. Proactive Monitoring & Push Devices (`/api/monitoring`)
- `POST /api/monitoring/devices/register` — Register an Expo/FCM push token for a device.
- `DELETE /api/monitoring/devices/deregister` — Deregister a push token.
- `GET /api/monitoring/devices` — List active registered devices for the current user.
- `POST /api/monitoring/vitals/check` — Evaluate vitals thresholds and trigger emergency alerts if abnormal.
- `POST /api/monitoring/test-alert` — Send a test multi-channel alert (Email/WhatsApp/SMS/Push).
- `GET /api/monitoring/...` — Query monitoring status and notification delivery history.

### 16. Menstrual Tracker & ML Forecasting (`/api/menstrual`)
- `GET /api/menstrual/{patient_id}` — Fetch logged menstrual cycle records.
- `GET /api/menstrual/{patient_id}/ml-forecast` — Generate ML-based next cycle, ovulation, and fertile window predictions.
- `POST /api/menstrual` — Log a new cycle/symptom entry.
- `PUT /api/menstrual/{log_id}` — Update an existing log.
- `DELETE /api/menstrual/{log_id}` — Delete a cycle log.

### 17. AI Telephony & Call Insights (`/api/telephony`)
- `POST /api/telephony/blood-bank-call` — Initiate an outbound Sarvam Samvaad AI voice call to verify blood group availability at a blood bank.
- `POST /api/telephony/emergency-call` (and `/broadcast-emergency-call`) — Initiate outbound emergency voice alerts to contacts/hospitals.
- `POST /api/telephony/webhook/sarvam-call-summary` (and `/webhook/emergency-call-summary`) — Receive Sarvam call summary webhook callbacks.
- `GET /api/telephony/webhook/recorded-calls` — List recorded/logged call summaries.
- `GET /api/telephony/blood-bank-call-insights/{call_id}` — Fetch live status, transcript, and structured blood availability outcome for a call.
- `GET /api/telephony/emergency-call-insights/{call_id}` — Fetch live status, transcript, and outcome for an emergency call.

---

### Example Request (`POST /api/safety/dispatch-email`)

```bash
curl -X POST http://localhost:8000/api/safety/dispatch-email \
  -H "Authorization: Bearer $ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "patient_id": "<patient-uuid>",
    "presenting_symptom": "Chest pain and shortness of breath",
    "recipient_email": "caregiver@example.com"
  }'
```
