# NegoAgent.ai

> **Agentic B2B Negotiation for UMKM — Powered by A2A & Human-in-the-Loop**
> Built for **GDG Software Development Tech League** (*Agentic Era: Human-AI Collaboration in the Digital Economy*).

## Key Features
- **Parallel Multi-Agent Negotiation (A2A):** Buyer Agent negotiates simultaneously with 3 Supplier Agents (each exposing an A2A Agent Card).
- **Real-time Split-Screen Dashboard:** Live streaming of 3 negotiation threads via Server-Sent Events (SSE) with price-drop tracking.
- **Dual-Side Human-in-the-Loop (HITL):**
  - **Owner (Buyer):** Must approve the Draft PO before sandbox payment executes.
  - **Supplier:** Can click **Take Over** to negotiate manually at any point.
- **Transparent Tool Logging:** Collapsible panel displaying real-time `tool_call` and A2A messages.
- **Sandbox Payment:** Midtrans / Xendit sandbox integration triggered only after Owner approval.

## Tech Stack
- **Frontend:** React + Vite + TypeScript + Tailwind CSS (PWA-ready)
- **Backend:** FastAPI + Python 3.11+ + SQLite + Server-Sent Events (SSE)
- **AI / Multi-Agent:** Google Gemini + Google ADK + A2A Protocol
- **Payment Sandbox:** Midtrans / Xendit (sandbox mode)

## System Prerequisites
- Python 3.11+
- Node.js 20+ & npm
- Google Gemini API Key

## Environment Variables
Copy `backend/.env.example` to `backend/.env` and fill in:
```env
GEMINI_API_KEY=your_gemini_api_key
PAYMENT_PROVIDER=midtrans
MIDTRANS_SERVER_KEY=your_sandbox_server_key
DATABASE_URL=sqlite:///./negoagent.db
```

## Getting Started

### 1. Backend (FastAPI)
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python seed.py
uvicorn main:app --reload --port 8000
```

### 2. Frontend (React + Vite + TypeScript + Tailwind)
```bash
cd frontend
npm install
npm run dev
```

## Usage Example
1. Open the Owner Dashboard (`http://localhost:5173`).
2. Enter a procurement request (e.g., *"Butuh 50 kg biji kopi robusta, budget maksimal Rp4.500.000, kirim sebelum Jumat"*) or click a **1-click Demo Preset**.
3. Watch 3 Supplier Agents negotiate in parallel. Optionally open `/supplier` in another tab to **Take Over** a supplier manually.
4. Review the comparison table and click **Setujui & Bayar Sandbox** to generate a sandbox payment link.

## Demo Credentials
- **Owner Demo Account:** No login required in MVP demo mode (1-click preset ready on homepage).
- **Supplier Takeover Panel:** Accessible at `/supplier`.

## Team Roles
- **Dodik (Kapten):** Frontend web, koordinator, video demo, proposal, QA alur pengguna
- **Okta:** Backend & agen AI
- **Zeen:** Backend & DevOps, agen AI bersama Okta
- **Wira:** Desain grafis & UI/UX

## License & Acknowledgments
- License: MIT
- Built with Google Gemini, ADK, A2A Protocol, FastAPI, React, Vite, and Tailwind CSS.
- AI assistance used for brainstorming, scaffolding, and documentation (declared in *Surat Pernyataan Orisinalitas*).
