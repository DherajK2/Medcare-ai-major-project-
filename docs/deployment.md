# Deployment Guide

MedCare AI supports cloud deployment using **Render** (Backend) + **Vercel** (Frontend) + **Supabase** (Database/Auth/Storage), as well as containerized **Docker Compose** deployments.

---

## 1. Supabase Setup (Required for All Deployments)

1. Create a project on [Supabase](https://supabase.com/).
2. From **Project Settings → API** and **Database**, collect:
   - `SUPABASE_URL`
   - `SUPABASE_ANON_KEY`
   - `SUPABASE_SERVICE_ROLE_KEY`
   - `DATABASE_URL` (use the PostgreSQL connection string with `postgresql+asyncpg://...`)
3. Open the **SQL Editor** in Supabase and run the scripts in `supabase/migrations/` sequentially:
   - `001_initial_schema.sql`
   - `002_rls_policies.sql`
   - `003_storage.sql`
   - `004_realtime.sql`
4. Verify the `medical-documents` storage bucket exists (created by `003_storage.sql`).

---

## 2. Backend Deployment on Render (`render.yaml`)

The repository includes a pre-configured `render.yaml` Blueprint:

- **Root Directory**: `backend`
- **Runtime**: Python `3.11.9`
- **Build Command**: `pip install --upgrade pip && pip install -r requirements.txt`
- **Start Command**: `uvicorn app.main:app --host 0.0.0.0 --port $PORT`
- **Health Check Path**: `/health`

### Required Render Environment Variables

Configure these secrets in the Render Dashboard (`sync: false` in `render.yaml`):

- `DATABASE_URL`
- `SUPABASE_URL`, `SUPABASE_ANON_KEY`, `SUPABASE_SERVICE_ROLE_KEY`
- `GEMINI_API_KEY` (and optionally `OPENROUTER_API_KEY`, `GROQ_API_KEY`)
- `PINECONE_API_KEY`, `PINECONE_INDEX` (`medical-ai`), `PINECONE_DIMENSION` (`768`)
- `SARVAM_API_KEY`, `SARVAM_SAMVAAD_API_KEY` (for voice STT/TTS and AI telephony)
- **Email over HTTPS (Port 443)**: `RESEND_API_KEY` (or `BREVO_API_KEY` / `SENDGRID_API_KEY`)
  > **Important:** Render Free Tier blocks outbound SMTP ports (`25`, `465`, `587`). Use an HTTPS Port 443 email provider (`Resend` or `Brevo`) in production on Render rather than Gmail SMTP.

---

## 3. Frontend Deployment on Vercel (`vercel.json`)

The root `vercel.json` builds the Vite React app from `frontend/`:

- **Build Command**: `cd frontend && npm install && npm run build`
- **Output Directory**: `frontend/dist`
- **SPA Rewrites**: Routes all paths to `/index.html`
- **Caching**: Sets `Cache-Control: public, max-age=31536000, immutable` for `/models/*` and `/assets/*`

### Required Vercel Environment Variables

- `VITE_API_URL` — Your deployed Render backend URL (e.g., `https://medcare-backend.onrender.com`)
- `VITE_SUPABASE_URL` — Your Supabase project URL
- `VITE_SUPABASE_ANON_KEY` — Your Supabase public anon key

> **Note:** `frontend/src/App.tsx` automatically sends a keep-alive `/health` ping every 9 minutes while open to help mitigate free-tier backend cold starts.

---

## 4. Docker Deployment

### Local Development Stack

```bash
docker compose -f deployment/docker-compose.yml up --build
```

Starts:
- `backend` on port `8000`
- `frontend` on port `3000`
- `redis` on port `6379`

### Production Stack

Production containers are defined in `deployment/Dockerfile.backend`, `deployment/Dockerfile.frontend`, and `deployment/docker-compose.prod.yml` (fronted by Nginx with `deployment/nginx.conf` and TLS certificates mounted at `./ssl`).

```bash
docker compose -f deployment/docker-compose.prod.yml up -d --build
```
