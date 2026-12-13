# MedCare AI — Family Health & Safety Platform

AI-powered health companion, clinical report analyzer, 3D anatomy visualizer, and automated emergency response platform for patients, families, and caregivers.

---

## Overview

**MedCare AI** unifies personal and family healthcare management into a single intelligent workspace. Caregivers and patients can manage multi-patient profiles, upload and analyze lab reports or prescriptions using multimodal AI and Retrieval-Augmented Generation (RAG), visualize affected organs on an interactive 3D human anatomy model, track vitals and menstrual cycle forecasts, receive multi-channel health alerts, and trigger automated multilingual AI emergency or blood bank voice calls powered by Sarvam Samvaad.

### Core Capabilities

- **Multilingual AI Health Companion (`ChatPage`)**: Grounded medical Q&A in English, Kannada, and Hindi backed by Google Gemini, OpenRouter/Groq fallbacks, and Pinecone vector search over the patient's uploaded records with source citations.
- **Clinical Report Analyzer (`ReportAnalyzer`)**: Upload PDFs or medical report images to extract structured biomarkers, compare historical vs. current labs, detect abnormal ranges, and surface plain-language explanations.
- **3D Human Anatomy & Biomarker Visualiser (`VisualisePage`)**: Interactive Three.js 3D anatomical atlas and cellular viewer mapping extracted biomarkers and conditions directly to organs (heart, brain, lungs, liver, kidneys, pancreas, intestine, eyes, skin).
- **Emergency SOS & AI Telephony (`EmergencyPage`, `telephony.py`, `sarvam_service.py`)**:
  - Automated outbound AI voice calls via **Sarvam Samvaad** (`v5` agents) for emergency medical dispatch and blood bank inventory verification, with live transcript polling and call insights.
  - One-click emergency dossier dispatch via **Email** (Resend / Brevo / SendGrid / SMTP), **WhatsApp**, and **SMS** (Twilio) to family members, emergency contacts, and attending doctors.
- **Proactive Vitals Monitoring & Alerts (`monitoring_service.py`, `AlertsPage`)**: Automated anomaly detection across BP, heart rate, SpO2, glucose, and temperature with severity classification (`HIGH`, `CRITICAL`) and push/email/SMS/WhatsApp notifications.
- **Medication & Adherence Scheduler (`MedicationsPage`, `scheduler_service.py`)**: Track dosages, schedules, adherence calendars, and automated medication reminders.
- **Menstrual Cycle & ML Forecasting (`MenstrualTrackerPage`, `menstrual_ml_service.py`)**: Log cycle history and symptoms with ML-based next-period and fertile-window predictions.
- **Healthcare & Blood Bank Locator (`MapPage`, `osm_provider.py`)**: Interactive Leaflet/OpenStreetMap search for nearby hospitals, clinics, pharmacies, and blood banks.
- **Family Access & Patient Isolation (`FamilyPage`, `PatientPage`)**: Role-based multi-patient management (`owner`, `caregiver`, `viewer`) enforced at both the FastAPI dependency layer and PostgreSQL Row-Level Security (RLS).

---

## Screenshots

### Landing & Patient Management

| Landing Page & Hero Overview | Patient Dashboard |
| :---: | :---: |
| ![Landing Page & Hero Overview](docs/screenshots/HeroSection_Dashboard.png) | ![Patient Dashboard](docs/screenshots/PatientDashboard.png) |

| Patient Profile Creation | Patient Health Data & Vitals Status |
| :---: | :---: |
| ![Patient Profile Creation](docs/screenshots/PatientCreatingPortal.png) | ![Patient Health Data & Vitals Status](docs/screenshots/PatientHealthDataStatus.png) |

### Clinical Report Analyzer & 3D Anatomy Visualiser

| Clinical Report Analyzer | Patient Biomarker-to-Organ 3D Mapping |
| :---: | :---: |
| ![Clinical Report Analyzer](docs/screenshots/ReportAnalyzer.png) | ![Patient Biomarker-to-Organ 3D Mapping](docs/screenshots/PatientBiomarkerToOrganMapping.png) |

| Selected Biomarker Organ Inspection | Interactive 3D Human Skull & Anatomy |
| :---: | :---: |
| ![Selected Biomarker Organ Inspection](docs/screenshots/SelectedBioMarkerToOrganMapping.png) | ![Interactive 3D Human Skull & Anatomy](docs/screenshots/HumanSkull.png) |

### Multilingual AI Chat, Voice & Care Network

| Multilingual AI Health Chatbot | Voice Mode in Multilingual Chatbot |
| :---: | :---: |
| ![Multilingual AI Health Chatbot](docs/screenshots/MultilingualChatBot.png) | ![Voice Mode in Multilingual Chatbot](docs/screenshots/VoiceModeInChatBotMultilingual.png) |

| Live Voice / Chat Conversation | Associated Doctors & Specialists |
| :---: | :---: |
| ![Live Voice / Chat Conversation](docs/screenshots/LiveConversation.png) | ![Associated Doctors & Specialists](docs/screenshots/DoctorsAssociatedToPatient.png) |

### Nearby Healthcare Maps, Emergency Dossier & Sarvam AI Voice Agent

| Nearby Healthcare & Clinic Listings | Automated Emergency Dossier Dispatch |
| :---: | :---: |
| ![Nearby Healthcare & Clinic Listings](docs/screenshots/NearByHealthcareListings.png) | ![Automated Emergency Dossier Dispatch](docs/screenshots/EmergencyDossierTriggered.png) |

| Blood Bank Directory with Active AI Voice Agent | Live Transcription of Blood Bank Voice Call |
| :---: | :---: |
| ![Blood Bank Directory with Active AI Voice Agent](docs/screenshots/MajorBloodBankListedWithVoiceAgentActive.png) | ![Live Transcription of Blood Bank Voice Call](docs/screenshots/LiveTranscriptionOfBloodBankVoiceAgent.png) |

---

## System Architecture

```text
+-------------------------------------------------------------------------+
|                        Frontend (React + Vite + TS)                     |
|  Landing | Auth | Dashboard | 3D Anatomy (Three.js) | Report Analyzer   |
|  Chat & Voice | Vitals & Alerts | Meds | Cycle ML | Emergency | Maps    |
+------------------------------------+------------------------------------+
                                     | HTTPS / REST / JWT
                                     v
+-------------------------------------------------------------------------+
|                       Backend (FastAPI + Uvicorn)                       |
|  17 API Routers (/api/*) | APScheduler Workers | Safety Triage Guard    |
|  Provider Abstraction (OCR, STT, TTS, Embeddings, Maps, Notifications)  |
+-------+-------------------------+-------------------------+-------------+
        |                         |                         |
        v                         v                         v
+---------------+       +-------------------+     +-----------------------+
|   Supabase    |       |  AI & Vector RAG  |     |  Comms & Telephony    |
| Postgres+RLS  |       | Gemini / OpenRouter|    | Sarvam Samvaad Voice  |
| Auth & Storage|       | Groq / Pinecone   |     | Resend / SMTP / Twilio|
+---------------+       +-------------------+     +-----------------------+
```

See [docs/architecture.md](docs/architecture.md) for detailed layer breakdowns, provider interfaces, and AI safety boundaries.

---

## Technology Stack

| Layer | Technologies |
| :--- | :--- |
| **Frontend** | React 18, TypeScript, Vite, Tailwind CSS, Zustand, React Router v6, Axios, Chart.js, Three.js, Leaflet / React-Leaflet, Lucide React |
| **Backend** | Python 3.11+, FastAPI, Uvicorn, Pydantic v2, SQLAlchemy 2 (asyncpg), Alembic, APScheduler, SlowAPI, Structlog |
| **AI, RAG & ML** | Google Gemini (`google-generativeai`), OpenRouter, Groq, Pinecone (`pinecone-client`), Sarvam AI (STT/TTS & Samvaad Voice Agents), Tesseract / PaddleOCR |
| **Database & Auth** | Supabase (PostgreSQL, Row-Level Security, Auth JWT, Storage), SQLite (`sarvam_calls.db` local call tracking fallback) |
| **Messaging & Maps** | Resend, Brevo, SendGrid, Gmail SMTP, Twilio (SMS / WhatsApp), Expo Push / Firebase FCM, OpenStreetMap Overpass/Nominatim |
| **Deployment** | Vercel (Frontend), Render (Backend via `render.yaml`), Docker & Docker Compose + Nginx |

---

## Repository Structure

```text
Medical-ai/
├── backend/
│   ├── app/
│   │   ├── api/routes/         # 17 FastAPI route modules (auth, patients, health, documents, safety, telephony, etc.)
│   │   ├── core/               # Config (Pydantic settings), dependencies, security, DB engine
│   │   ├── models/             # SQLAlchemy ORM models (Patient, HealthRecord, Medication, Alert, etc.)
│   │   ├── providers/          # Swappable provider abstractions (ocr, stt, tts, embeddings, maps, notifications)
│   │   ├── schemas/            # Pydantic request/response schemas
│   │   ├── services/           # Business logic (gemini, sarvam, monitoring, safety, rag, alert_messaging, etc.)
│   │   ├── utils/              # Logging and helper utilities
│   │   ├── workers/            # APScheduler background jobs
│   │   └── main.py             # FastAPI app entrypoint & router registration
│   ├── tests/                  # Pytest unit & isolation tests
│   └── requirements.txt
├── frontend/
│   ├── public/                 # Static assets & 3D organ/anatomy textures
│   ├── src/
│   │   ├── components/         # UI components (anatomy, chat, emergency, health, maps, medication, etc.)
│   │   ├── pages/              # Application pages (Landing, Dashboard, Visualise, ReportAnalyzer, Emergency, etc.)
│   │   ├── store/              # Zustand state stores (authStore, etc.)
│   │   └── App.tsx             # Route definitions & keep-alive ping
│   └── package.json
├── database/                   # Alembic configuration, migrations, and seed helpers
├── supabase/                   # Supabase SQL migrations (001 schema, 002 RLS, 003 storage, 004 realtime)
├── deployment/                 # Dockerfiles, docker-compose.yml, docker-compose.prod.yml, nginx.conf
├── docs/                       # Detailed architecture, API, deployment, and security documentation
├── .env.example                # Environment variable template
├── render.yaml                 # Render backend deployment blueprint
└── vercel.json                 # Vercel frontend build & rewrite config
```

---

## Quick Start

### Prerequisites

- **Python** `3.11+`
- **Node.js** `20+`
- **Supabase** project (PostgreSQL + Auth + Storage)
- **Google Gemini API key** (and optional OpenRouter / Groq keys)
- **Pinecone** account & index (`768` dimensions)
- Optional: **Sarvam AI** key (voice calls/STT/TTS), **Resend / Brevo / SMTP** (email alerts), **Twilio** (SMS/WhatsApp), **Docker & Docker Compose**

### 1. Clone & Configure Environment

```bash
git clone https://github.com/DherajK2/Medcare-ai-major-project-.git
cd Medcare-ai-major-project-
cp .env.example backend/.env
```

Fill in the required credentials in `backend/.env` and `frontend/.env` (never commit `.env` files).

### 2. Database & Supabase Setup

Run the SQL migrations in `supabase/migrations/` in order inside your Supabase SQL Editor (or via Supabase CLI):

1. `supabase/migrations/001_initial_schema.sql`
2. `supabase/migrations/002_rls_policies.sql`
3. `supabase/migrations/003_storage.sql`
4. `supabase/migrations/004_realtime.sql`

> On startup, FastAPI also validates/creates missing ORM tables via SQLAlchemy metadata in `lifespan()`.

### 3. Running Locally

**Backend (FastAPI on port `8000`):**

```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

**Frontend (Vite dev server on port `5173`):**

```bash
cd frontend
npm install
npm run dev
```

*(Alternatively, from the repository root, `npm run dev` starts the frontend if root packages are installed; see `Setup.md`.)*

### 4. Running Tests

```bash
# Backend tests
cd backend && pytest tests/ -v

# Frontend tests
cd frontend && npm run test
```

---

## Environment Variables

| Variable | Required | Description |
| :--- | :---: | :--- |
| `DATABASE_URL` | Yes | Async PostgreSQL connection string (`postgresql+asyncpg://...`) |
| `SUPABASE_URL` | Yes | Supabase project URL |
| `SUPABASE_ANON_KEY` | Yes | Supabase public anon key |
| `SUPABASE_SERVICE_ROLE_KEY` | Yes | Supabase service role key (backend only, keep secret) |
| `SECRET_KEY` | Yes | JWT/application secret key (32+ chars in production) |
| `GEMINI_API_KEY` | Yes | Google Gemini API key for chat, RAG, and report analysis |
| `OPENROUTER_API_KEY` | Optional | Fallback LLM provider key |
| `GROQ_API_KEY` | Optional | Fast fallback LLM inference key |
| `PINECONE_API_KEY` | Yes | Pinecone API key for document vector search |
| `PINECONE_INDEX` | Yes | Pinecone index name (default: `medical-ai`, `768` dims) |
| `SARVAM_API_KEY` | Optional | Sarvam AI key for multilingual STT/TTS |
| `SARVAM_SAMVAAD_API_KEY` | Optional | Sarvam Samvaad key for outbound AI emergency & blood bank calls |
| `RESEND_API_KEY` / `BREVO_API_KEY` | Optional | HTTPS Port 443 email APIs (recommended for cloud hosts like Render) |
| `SMTP_HOST`, `SMTP_PORT`, `SMTP_USER`, `SMTP_PASSWORD` | Optional | SMTP email transport (works locally; blocked on Render free tier) |
| `TWILIO_ACCOUNT_SID`, `TWILIO_AUTH_TOKEN`, `TWILIO_FROM_NUMBER` | Optional | Twilio SMS & WhatsApp alerts |
| `VITE_API_URL` | Yes (FE) | Backend API base URL for the frontend |
| `VITE_SUPABASE_URL` / `VITE_SUPABASE_ANON_KEY` | Yes (FE) | Frontend Supabase client credentials |

---

## Deployment

- **Backend (Render)**: Configured via `render.yaml` (`rootDir: backend`, `uvicorn app.main:app --host 0.0.0.0 --port $PORT`, health check at `/health`).
- **Frontend (Vercel)**: Configured via `vercel.json` (`cd frontend && npm install && npm run build`, SPA rewrites, immutable cache headers for `/models/*` and `/assets/*`).
- **Docker**: See `deployment/docker-compose.yml` (development) and `deployment/docker-compose.prod.yml` (production with Nginx).

Full instructions are available in [docs/deployment.md](docs/deployment.md).

---

## Security & AI Safety

- **Authentication & Isolation**: Supabase Auth JWT verification paired with per-patient `family_relationships` role checks and PostgreSQL Row-Level Security (RLS) policies.
- **API & Operational Protections**: Rate limiting on auth (`10/minute`) and AI (`30/minute`) routes, CORS middleware, audit logging (`audit_logs`), and non-debug OpenAPI suppression in production (`DEBUG=false`).
- **AI Safety Guardrails**: Deterministic distress & clinical red-flag triage (`safety_service.py`) in English, Kannada, and Hindi that escalates severe symptoms (chest pain, breathing difficulty, unconsciousness, arterial bleeding) directly to emergency guidance (`112` / `108` / `1066`), family alerting, and emergency dispatch rather than relying solely on generative output. The AI **does not** replace licensed medical professionals or prescribe treatments.

For more details, see [docs/security.md](docs/security.md) and [docs/api.md](docs/api.md).
