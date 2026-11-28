# 📅 FlowDay

> **Intelligent Daily Schedule Reflow** — Automatically arrange tasks around fixed commitments, adapt in real-time when things run late, and learn from actual task durations.

<div align="center">

![FlowDay Logo](frontend/src/assets/logo.svg)

[![GitHub Pages](https://img.shields.io/badge/Live%20Demo-GitHub%20Pages-00a8cc?style=for-the-badge&logo=github)](https://c-lakshanaa.github.io/FlowDay/)
[![Backend API](https://img.shields.io/badge/API%20Docs-Render-46E3B7?style=for-the-badge&logo=render)](https://flowday-mhkf.onrender.com/docs)
[![Python](https://img.shields.io/badge/Python-3.11+-3776ab?style=for-the-badge&logo=python)](https://www.python.org/)
[![Angular](https://img.shields.io/badge/Angular-17-dd0031?style=for-the-badge&logo=angular)](https://angular.io/)
[![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)

</div>

---

## 🎯 Introduction

FlowDay solves a real problem: **your calendar is a mess because you don't know where your tasks fit**. You have fixed commitments (lectures, meetings, gym) and flexible tasks (reading, assignments, emails) with different deadlines and priorities, but no way to automatically arrange them without manual replanning every time something changes.

FlowDay uses **Google OR-Tools CP-SAT constraint solver** to intelligently place tasks into available gaps, respecting deadlines, priorities, and task dependencies. When a meeting runs 30 minutes over, one click re-solves the entire rest of your day—no manual reorganization needed.

---

## ✨ Features

| Feature | What It Does |
|---------|-------------|
| 🤖 **Smart Scheduling** | CP-SAT solver places tasks into free gaps while respecting deadlines, priorities, and time windows |
| ⚡ **Real-Time Disruption Handling** | Meeting ran late? One click extends it, and the solver instantly re-arranges everything after |
| 🔄 **Auto-Detection** | Background polling every 60s notices when the clock passes an event's end without a disruption—auto-fixes it |
| 🔗 **Task Dependencies** | Mark Task B as depending on Task A; B never starts before A finishes, and both defer to backlog if A can't fit |
| 📚 **Duration Learning** | Scikit-learn model learns from your actual completion times; predicts better durations for future similar tasks |
| 🗣️ **Natural Language Parsing** | Type "call mom urgent today 15 min" → system parses it into structured fields with Groq LLM |
| 📱 **Week View Calendar** | Visual 7-day grid with color-coded blocks, overlap handling, dependency arrows, and live current-time line |
| 💾 **Persistent Storage** | Browser `localStorage` saves your schedule locally; completion logs stored as JSON on backend |
| 📋 **Backlog Management** | Tasks that don't fit get a backlog section with priority sorting and "MISSED" flags for overdue items |
| ⏰ **Time Window Constraints** | Set earliest-start and latest-end times for each task—solver respects both |
| 🎨 **Professional UI** | Matte beige/brown theme with Teams-inspired sidebar, mini calendar, and toast notifications |

---

## 🛠️ Technologies

### **Backend**
- **Framework:** FastAPI (Python 3.11+)
- **Solver:** Google OR-Tools CP-SAT
- **Data Validation:** Pydantic v2
- **ML Prediction:** scikit-learn (GradientBoostingRegressor)
- **LLM Parsing:** Groq API (qwen/qwen3.8-27b)
- **Persistence:** JSON + file locks
- **CI/CD:** GitHub Actions, GitLab CI

### **Frontend**
- **Framework:** Angular 17 (standalone components)
- **Reactivity:** RxJS
- **HTTP Client:** Angular HttpClient
- **State:** localStorage (browser-based)
- **Styling:** Custom CSS (matte beige/brown theme)
- **Build:** ng build with optimizations

### **Infrastructure**
- **Frontend Hosting:** GitHub Pages
- **Backend Hosting:** Render (free tier)
- **Version Control:** Git (GitHub + GitLab)

---

## ⌨️ Keyboard Shortcuts & Interactions

| Action | How |
|--------|-----|
| **Add Task** | Click `➕ Add Task` in sidebar or header; type task description in parse field or fill form |
| **Parse Natural Language** | Type in "Describe your task" box, press `→` button or Enter |
| **Change Task Date** | Global Add Task shows day dropdown; click per-day `+` button for that specific day |
| **Schedule Disruption** | Click a fixed event block → disruption panel appears → set new end time → click "Apply" |
| **Mark Task Complete** | Backend API only (frontend UI doesn't expose this yet) |
| **View Today** | Click "🎯 Today" button in mini calendar sidebar |
| **Navigate Month** | Use `‹` and `›` buttons in sidebar mini calendar |
| **Backlog Interactions** | Click `🕒 Schedule` to place task on a day, or `🗑️ Delete` |
| **Clear All** | Click `🗑️ Clear Schedule` button (removes all tasks, keeps events) |
| **Reset to Template** | Click `🔄 Reset Template` to reload demo fixture |

---

## 🏗️ The Process

### **Sprint 1: Foundation (Complete)**
- ✅ Define data model: `FixedEvent`, `FlexibleTask`, `DaySchedule`
- ✅ Implement OR-Tools CP-SAT solver skeleton
- ✅ Design calendar grid layout (7-day, minute-based positioning)
- ✅ Create dummy fixtures for testing
- ✅ Build static schedule generation

### **Sprint 2: Core Reflow Logic (Complete)**
- ✅ Implement disruption triggers (event overrun, task overrun)
- ✅ Map constraints: locked events, deadline preservation, priority ordering
- ✅ Build manual "mark disruption" UI action
- ✅ Wire disruption → re-solve → explanations
- ✅ Visualize reflowed schedule with toast notifications

### **Sprint 3: Validation & Polish (Complete)**
- ✅ Handle edge cases: infeasible tasks, cascading disruptions, dependent tasks
- ✅ Build correctness test suite (20+ solver tests, 8+ ML tests)
- ✅ Integrate reflow into weekly-calendar component
- ✅ Add explanability text ("Task X moved from 2pm to 3pm because...")
- ✅ UI polish: priority badges, deadline warnings, backlog section
- ✅ Groq LLM integration for natural language parsing
- ✅ localStorage persistence across browser refreshes
- ✅ Deploy to GitHub Pages + Render

---

## 📚 What I Learned

1. **Constraint Satisfaction is Hard** — Writing greedy schedulers is easy; writing *correct* ones is hard. CP-SAT handles the edge cases that manual algorithms miss (overlaps, precedence, optional intervals).

2. **User Mental Model Matters** — The calendar grid *looks* simple but required deep thought on:
   - How to show overlapping tasks without confusion
   - Where to position dependency arrows
   - How to highlight deadline urgency vs priority
   - Making backlog feel "not punishing" (it's a feature, not a failure)

3. **Real-time is About Trust** — Users need to understand *why* tasks moved. Plain-English explanations ("Task B was rescheduled from 2pm to 4pm because Task A's meeting ran 30 minutes over") build confidence.

4. **LLM Parsing is Practical** — Groq's free tier (qwen model) is fast and accurate enough for real-world task descriptions. The heuristic fallback ensures it works without an API key.

5. **localStorage is Powerful for Single-User Apps** — No backend database needed for a personal planner. Just JSON in localStorage + append-only logs for analytics.

6. **TypeScript Saves Time** — Full type coverage from backend (Pydantic) to frontend (TypeScript interfaces) means refactoring is fearless. Renaming a field is a 2-second change, not a 30-minute hunt.

---

## 🚀 How It Could Be Improved

### **High-Priority (1–2 weeks)**
- 🔐 **User Authentication** — sign up, log in, encrypted schedule storage
- 💾 **Real Database** — PostgreSQL instead of JSON files; sync across devices
- 📱 **Mobile App** — React Native or Flutter version
- 🔔 **Push Notifications** — remind users 5 min before task start, deadline approaching, etc.
- 📊 **Analytics Dashboard** — see which categories take longest, deadline hit rate, priority distribution

### **Medium-Priority (2–4 weeks)**
- 📆 **Google Calendar Integration** — pull fixed events from Google Calendar, push completed tasks back
- 🎨 **Dark Mode** — toggle theme (currently only light beige/brown)
- 🌍 **Timezone Support** — handle users across time zones
- 👥 **Shared Schedules** — collaborative family/team planning
- 🧠 **Smarter ML** — LightGBM or XGBoost instead of GradientBoosting; feature engineering on task type, time-of-day, day-of-week

### **Nice-to-Have (4+ weeks)**
- 🎙️ **Voice Input** — say "add reading for 30 minutes due by 3pm" and have it parsed
- 🔄 **Recurring Tasks** — "every Monday study for exam"
- 📈 **Scenario Planning** — "what if I add 2 more meetings on Friday?"
- 🤖 **Auto-Disruption Detection** — no manual "mark disruption" needed; wearable or calendar API triggers it
- 🌱 **Habit Tracking** — weekly/monthly stats on task completion rate, longest task, most common category

---

## 🎮 How to Run the Project

### **Prerequisites**
- Node.js 22+
- Python 3.11+
- Git

### **Backend Setup**

```bash
# Clone repo
git clone https://gitlab.prismatica.in/intern-b1-2026/flowday.git
cd flowday/backend

# Create virtual environment
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # macOS/Linux

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
# Create .env file with:
# GROQ_API_KEY=your_groq_api_key_here

# Run tests (optional)
python -m pytest tests/ -v

# Start dev server
uvicorn app.main:app --reload --port 5000
```

**Backend runs at:** `http://localhost:5000`  
**Swagger UI:** `http://localhost:5000/docs`

### **Frontend Setup**

```bash
# In a separate terminal, from project root
cd frontend

# Install dependencies
npm ci

# Start dev server
ng serve --open
```

**Frontend runs at:** `http://localhost:4200`

### **Quick Test**

```bash
# In browser, visit frontend http://localhost:4200
# Click "+ Add Task"
# Type: "gym 7am-8am"
# Click "→" to parse
# Click "Add task"
# Watch the schedule update on the calendar
```

### **Production Build**

```bash
# Frontend
cd frontend
ng build --configuration production

# Backend (deployed separately to Render)
# Just push to GitHub/GitLab; CI/CD deploys automatically
```

---

## 📹 Video Walkthrough

A live demo showing the full flow:
1. **Add a task via natural language** ("call mom urgent today 15 min")
2. **See it auto-scheduled** in the calendar grid
3. **Trigger a disruption** (meeting runs 30 min over)
4. **Watch tasks re-arrange** automatically
5. **Check the backlog** for tasks that didn't fit
6. **Mark task complete** and see ML duration prediction improve

*(Video link would go here — currently recorded as GIF or MP4)*

---

## 📂 Project Structure

```
FlowDay/
├── backend/
│   ├── app/
│   │   ├── models.py              # Pydantic models
│   │   ├── solver.py              # CP-SAT solver logic
│   │   ├── fixtures.py            # Demo schedules
│   │   ├── task_parser.py         # Groq LLM + heuristic parser
│   │   ├── duration_model.py      # scikit-learn predictor
│   │   ├── persistence.py         # Completion log I/O
│   │   ├── validation.py          # Input validation
│   │   └── main.py                # FastAPI app + endpoints
│   ├── tests/
│   │   ├── test_solver.py         # 20+ solver tests
│   │   └── test_duration_model.py # 8+ ML tests
│   ├── data/
│   │   └── completion_log.json    # Append-only log
│   └── requirements.txt
│
├── frontend/
│   ├── src/
│   │   ├── app/
│   │   │   ├── models/            # TypeScript interfaces
│   │   │   ├── services/          # HTTP layer
│   │   │   ├── weekly-calendar/   # Main calendar view
│   │   │   └── task-editor/       # Task form + parser
│   │   ├── environments/          # Config (dev/prod)
│   │   ├── styles.css             # Global styles
│   │   └── main.ts                # Entry point
│   ├── angular.json               # Build config
│   └── package.json
│
├── docs/
│   ├── sprint-plan.md             # 3-week sprint plan
│   └── Project_Document.md        # Full reference
│
├── .github/workflows/
│   ├── backend-ci.yml             # Python tests
│   └── deploy-pages.yml           # Build & deploy frontend
│
├── .gitlab-ci.yml                 # GitLab CI
├── README.md                      # This file
└── LICENSE
```

---

## 🧪 Testing

```bash
# Backend tests (Python)
cd backend
python -m pytest tests/ -v --tb=short

# Frontend tests (Angular) — optional
cd frontend
ng test

# Manual smoke test
curl http://localhost:5000/schedule/demo
```

---

## 🔗 Links

| Resource | URL |
|----------|-----|
| **Live Demo** | [https://c-lakshanaa.github.io/FlowDay/](https://c-lakshanaa.github.io/FlowDay/) |
| **API Docs** | [https://flowday-mhkf.onrender.com/docs](https://flowday-mhkf.onrender.com/docs) |
| **GitLab Repo** | [https://gitlab.prismatica.in/intern-b1-2026/flowday](https://gitlab.prismatica.in/intern-b1-2026/flowday) |
| **Sprint Plan** | [docs/sprint-plan.md](docs/sprint-plan.md) |
| **Full Docs** | [docs/Project_Document.md](docs/Project_Document.md) |

---

## 📄 License

MIT License — see [LICENSE](LICENSE) file for details.

---

## 👨‍💻 Authors

Built as a 3-week sprint project exploring constraint-based scheduling, real-time disruption handling, and intelligent task prioritization.

---

<div align="center">

**⭐ If this project helped you, consider leaving a star on GitHub! ⭐**

Made with ❤️ using OR-Tools, FastAPI, and Angular

</div>
