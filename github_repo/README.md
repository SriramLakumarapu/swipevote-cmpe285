# SwipeVote 🎬

A mobile-first swipe-to-vote web app featuring 101 classic and modern movies. Swipe right to love it, left to pass. See global vote results across all users.

---

## How to Run

### Backend (Python/Flask + SQLite)

```bash
cd backend
pip install flask flask-cors
python seed.py      # Seeds 101 movies into votes.db
python server.py    # Starts API on http://localhost:3001
```

### Frontend (zero dependencies)

Open `frontend/index.html` directly in your browser, or serve it:

```bash
cd frontend
python3 -m http.server 8080
# Open http://localhost:8080
```

**Note:** Backend must be running at `localhost:3001` before opening the frontend.

---

## Architecture

The backend is a Flask REST API backed by SQLite (`votes.db`). Three endpoints handle all data flow:
- `GET /items` — returns all 101 seeded movies
- `POST /vote` — records a vote; uses `INSERT OR IGNORE` with a `UNIQUE(session_id, item_id)` constraint to prevent double-counting
- `GET /results` — returns aggregate yes/no counts per movie via a LEFT JOIN

The frontend is a single `index.html` file with vanilla JS (no frameworks, no build step). State is managed in a plain JS object; the UI re-renders on every state change. Touch and mouse drag events are handled directly on the card DOM element. Session identity is stored in `sessionStorage` as a randomly generated ID — anonymous but persistent within a browser tab session.

**Dedup strategy:** SQLite's `UNIQUE(session_id, item_id)` constraint + `INSERT OR IGNORE` means a user re-voting on the same item silently no-ops at the DB level. No extra application logic needed.

**Persistence choice:** SQLite was chosen because it requires zero setup, has no external dependencies, and is sufficient for a single-server local demo. For production with multiple users, Postgres would be the right upgrade path.

---

## Requirements Completed

### Core (Section 3.1)
- ✅ Voting theme: 101 movies from TMDB poster images
- ✅ 101 distinct items with image and description
- ✅ Swipe-card interface with touch + mouse drag
- ✅ Swipe right = Yes, swipe left = No
- ✅ Visual feedback: card tilt, green/red overlay with YES/NOPE label
- ✅ Smooth transition after each vote (fly-off animation)
- ✅ Results view with aggregate yes/no counts, three sort modes
- ✅ Real backend (Flask + SQLite), not localStorage
- ✅ End-of-deck state with personal stats + link to results

### Stretch Goals Completed
- ✅ Anonymous session ID (sessionStorage) — votes remembered per session
- ✅ Sort/filter: Most Loved, Most Divisive, Most Voted

### Known Issues
- Results don't auto-refresh; switching to the Results tab triggers a fresh fetch
- No undo (stretch goal not implemented)
- No real-time WebSocket updates

---

## AI Notes

See `AI_NOTES.md`
