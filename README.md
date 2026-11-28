<div align="center">

# 📅 FlowDay

**Intelligent Daily Schedule Reflow**

[![Live Demo](https://img.shields.io/badge/🚀%20LIVE%20DEMO-GitHub%20Pages-00a8cc?style=flat-square)](https://c-lakshanaa.github.io/FlowDay/)
[![API Docs](https://img.shields.io/badge/📚%20API%20DOCS-Render-46E3B7?style=flat-square)](https://flowday-mhkf.onrender.com/docs)
[![Python](https://img.shields.io/badge/Python-3.11+-3776ab?style=flat-square&logo=python)](https://www.python.org/)
[![Angular](https://img.shields.io/badge/Angular-17-dd0031?style=flat-square&logo=angular)](https://angular.io/)
[![OR-Tools](https://img.shields.io/badge/OR--Tools-CP--SAT-blue?style=flat-square)](https://developers.google.com/optimization)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

![FlowDay Logo](frontend/src/assets/logo.svg#gh-light-mode-only)

</div>

---

## 🎯 What is FlowDay?

You have **tasks** (reading, assignments, emails) and **fixed commitments** (meetings, lectures, gym). FlowDay **automatically arranges your tasks into free time slots** while respecting deadlines, priorities, and task dependencies.

> **One click.** Meeting ran 30 minutes late? The entire rest of your day re-solves automatically. No manual replanning. No stress.

---

## ✨ Core Features

| Feature | What It Does |
|---------|-------------|
| 🤖 **Smart Solver** | CP-SAT constraint solver places tasks into free gaps |
| ⚡ **Real-Time Reflow** | Meeting runs late → one click → entire schedule updates |
| 🧠 **ML Duration Learning** | Learns from past tasks; predicts better durations |
| 🗣️ **Natural Language** | "gym 7am-8am" → auto-fills form with Groq LLM |
| 📱 **Week View Calendar** | Beautiful grid with live time line, dependency arrows |
| 🔗 **Task Dependencies** | Mark Task B depends on Task A → never placed before A |
| 📊 **Backlog Management** | Tasks that don't fit → smart backlog with priority sort |
| 💾 **Browser Storage** | localStorage keeps schedule (no account needed) |
| 🎨 **Professional UI** | Matte brown/beige theme, responsive, accessible |
| ⏰ **Time Windows** | Set earliest-start and latest-end for each task |
| 🔔 **Deadline Warnings** | 1-hour warning banner for tasks approaching deadline |

---

## 🛠️ Tech Stack

**Backend:** FastAPI • Python 3.11 • Google OR-Tools • Pydantic v2 • scikit-learn • Groq API  
**Frontend:** Angular 17 • RxJS • TypeScript • CSS Grid  
**Infrastructure:** GitHub Pages • Render • GitHub Actions  
**Database:** Browser localStorage + JSON file (completion logs)

---

## 🎮 Quick Start

### **Backend**

```bash
cd backend
python -m venv .venv
.venv\Scripts\activate  # Windows
pip install -r requirements.txt

# Create .env
echo GROQ_API_KEY=your_key_here > .env

# Run
uvicorn app.main:app --reload --port 5000
```

**API:** http://localhost:5000/docs

### **Frontend**

```bash
cd frontend
npm ci
ng serve --open
```

**App:** http://localhost:4200

### **Quick Test**

1. Open http://localhost:4200
2. Click `➕ Add Task`
3. Type: `"gym 7am-8am"`
4. Click `→` button
5. Watch the calendar update!

---

## ⌨️ Keyboard Shortcuts & Actions

| Action | How |
|--------|-----|
| **Add Task** | Click `➕ Add Task` button (top-left sidebar or header) |
| **Parse Text** | Type in "Describe your task" box, press `→` or Enter |
| **Change Task Date** | Select day from dropdown when adding globally, or click per-day `+` |
| **Trigger Disruption** | Click a fixed event block → set new end time → `Apply` |
| **View Backlog** | Scroll down — shows tasks that didn't fit, sorted by priority |
| **Go to Today** | Click `🎯 Today` button in sidebar |
| **Clear All** | Click `🗑️ Clear Schedule` (removes tasks only) |
| **Reset Demo** | Click `🔄 Reset Template` to reload fixture |

---

## 📚 Documentation

| Document | What It Contains |
|----------|-----------------|
| [Sprint Plan](docs/sprint-plan.md) | 3-week development sprints, edge cases, outcomes |
| [Project Document](docs/Project_Document.md) | Full technical reference, every component explained |
| [Backend API](https://flowday-mhkf.onrender.com/docs) | Live Swagger UI with all endpoints |

---

## 🏗️ How We Built It

### **Week 1: Foundation**
- Designed data model (FixedEvent, FlexibleTask, DaySchedule)
- Implemented OR-Tools CP-SAT solver skeleton
- Built calendar grid from scratch (CSS Grid + Angular)
- Created demo fixtures

### **Week 2: Core Reflow Logic**
- Implemented disruption system (manual "mark disruption" UI)
- Wired re-solve workflow with explanations
- Built toast notifications
- Integrated task dependencies

### **Week 3: Validation & Polish**
- Wrote 20+ solver tests + 8+ ML tests
- Integrated Groq LLM parser (replaces OpenAI)
- Added localStorage persistence
- Polished UI: priority badges, deadline warnings, backlog section
- Deployed to GitHub Pages + Render

---

## 💡 What I Learned

1. **Constraint Satisfaction is Hard** — Greedy algorithms fail on edge cases. CP-SAT handles overlaps, precedence, optional intervals naturally.

2. **UX Requires Transparency** — Users need to understand *why* tasks moved. Plain-English explanations build trust.

3. **LLM Parsing Works** — Groq's free tier (qwen model) is fast and accurate enough for real-world task descriptions. Heuristic fallback ensures robustness.

4. **localStorage is Powerful** — For single-user apps, browser storage eliminates backend database complexity while staying responsive.

5. **TypeScript > Python for Data Flow** — Full type coverage from backend (Pydantic) to frontend (TypeScript) makes refactoring fearless.

6. **Custom UI Beats Libraries** — Building the calendar from scratch gave us pixel-perfect control and eliminated dependency bloat.

---

## 🚀 Future Enhancements

### **High Priority (1–2 weeks)**
- 🔐 User authentication & cloud sync
- 📱 Mobile app (React Native / Flutter)
- 🔔 Push notifications (deadline reminders)
- 📊 Analytics dashboard (which categories take longest, deadline hit rate)

### **Medium Priority (2–4 weeks)**
- 📆 Google Calendar integration (pull events, push completions)
- 🎨 Dark mode toggle
- 🌍 Timezone support
- 👥 Shared schedules (family/team planning)
- 🧠 Smarter ML (LightGBM, feature engineering)

### **Nice-to-Have (4+ weeks)**
- 🎙️ Voice input ("add reading 30 min by 3pm")
- 🔄 Recurring tasks ("every Monday study for exam")
- 📈 Scenario planning ("what if I add 2 more meetings?")
- 🤖 Auto-disruption detection (no manual reporting)
- 🌱 Habit tracking (weekly/monthly stats)

---

## 📂 Project Structure

```
FlowDay/
├── backend/
│   ├── app/
│   │   ├── models.py              # Pydantic models
│   │   ├── solver.py              # CP-SAT solver
│   │   ├── task_parser.py         # Groq LLM parser
│   │   ├── duration_model.py      # scikit-learn predictor
│   │   ├── persistence.py         # Completion log I/O
│   │   └── main.py                # FastAPI endpoints
│   ├── tests/
│   │   ├── test_solver.py         # 20+ tests
│   │   └── test_duration_model.py # 8+ tests
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── weekly-calendar/   # Main calendar view
│   │   │   ├── task-editor/       # Task form
│   │   │   └── services/          # HTTP layer
│   │   └── assets/
│   │       └── logo.svg           # FlowDay logo
│   └── angular.json
│
├── docs/
│   ├── sprint-plan.md
│   └── Project_Document.md
│
└── README.md                      # This file
```

---

## 🧪 Testing

```bash
# Backend unit tests
cd backend
python -m pytest tests/ -v

# Manual smoke test
curl http://localhost:5000/schedule/demo
```

---

## 🔗 Links

| Resource | URL |
|----------|-----|
| **Live Demo** | [https://c-lakshanaa.github.io/FlowDay/](https://c-lakshanaa.github.io/FlowDay/) |
| **Backend API** | [https://flowday-mhkf.onrender.com/docs](https://flowday-mhkf.onrender.com/docs) |
| **GitHub Repo** | [https://github.com/C-LAKSHANAA/FlowDay](https://github.com/C-LAKSHANAA/FlowDay) |
| **Sprint Plan** | [docs/sprint-plan.md](docs/sprint-plan.md) |
| **Full Docs** | [docs/Project_Document.md](docs/Project_Document.md) |

---

## 📄 License

MIT License — see [LICENSE](LICENSE) file for details.

---

<div align="center">

**Made with ❤️ using OR-Tools, FastAPI, and Angular**

If this project helped you, consider leaving a ⭐ on GitHub!

</div>
