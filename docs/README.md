# MailMind — Smart Email Triage System
### Shubhshastra Hackathon 2026

> AI-powered email classification, prioritization, and auto-reply system with Hindi/Hinglish support.

---

## Features
- **4-category classification** — Urgent, Support, Normal, Spam
- **Confidence scoring** — shows how sure the AI is
- **Auto-reply generation** — context-aware reply drafts
- **Hindi & Hinglish support** — India-specific language detection
- **Real-time queue** — live dashboard with priority scores
- **Department routing** — auto-assigns to right team
- **Offline fallback** — works without backend too

---

## Project Structure

```
mailmind/
├── backend/
│   ├── main.py                  ← FastAPI app entry point
│   ├── requirements.txt         ← Python dependencies
│   ├── models/
│   │   └── schemas.py           ← Pydantic request/response models
│   ├── routers/
│   │   ├── classify.py          ← POST /api/classify
│   │   ├── stats.py             ← GET  /api/stats
│   │   └── health.py            ← GET  /
│   ├── services/
│   │   ├── classifier.py        ← Core AI classification logic
│   │   └── reply_generator.py   ← Auto-reply templates
│   └── utils/
│       ├── database.py          ← In-memory email log store
│       └── ticket.py            ← Ticket ID generator
│
├── frontend/
│   ├── index.html               ← Main dashboard UI
│   └── assets/
│       ├── css/style.css        ← All styles
│       └── js/
│           ├── app.js           ← API calls, rendering, logic
│           └── samples.js       ← Sample email data
│
└── docs/
    └── README.md                ← This file
```

---

## Quick Start

### Step 1 — Start Backend
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

### Step 2 — Open Frontend
```bash
# Simply open in browser:
open frontend/index.html

# OR serve with Python:
cd frontend
python -m http.server 3000
# then open http://localhost:3000
```

### Step 3 — Test API
Open: **http://localhost:8000/docs**

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Health check |
| POST | `/api/classify` | Classify an email |
| GET | `/api/emails` | Get all classified emails |
| GET | `/api/stats` | Get category counts |
| GET | `/docs` | Swagger UI |

### Example Request — POST /api/classify
```json
{
  "sender": "ceo@company.com",
  "subject": "URGENT: Server is down",
  "body": "Production is completely down, fix immediately!",
  "language": "en"
}
```

### Example Response
```json
{
  "category": "urgent",
  "confidence": 0.89,
  "scores": { "urgent": 72.0, "support": 14.0, "normal": 8.0, "spam": 6.0 },
  "auto_reply": "Dear Ceo,\n\nYour email has been flagged as URGENT...",
  "department": "Engineering / On-Call Team",
  "priority_score": 9,
  "ticket_id": "MM-482931",
  "language_detected": "English"
}
```

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.11, FastAPI, Uvicorn |
| Frontend | HTML5, CSS3, Vanilla JS |
| AI/NLP | Keyword scoring + pattern detection |
| Data | In-memory (upgradeable to PostgreSQL) |

---

## Team
Built at **Shubhshastra Hackathon 2026**
