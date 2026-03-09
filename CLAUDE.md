# Sports Agent — Project Instructions

## Project Context
- Learning/exploration project for Strands Agents + Claude multi-agent patterns
- Audience: solo developer, exploring freely
- No fixed curriculum — pick concepts from `tasks/todo.md` backlog

## Workflow
- YOLO mode: create files, folders, run scripts without asking for confirmation
- Write plans to `tasks/todo.md` before implementing non-trivial features
- Update `tasks/lessons.md` after any user correction
- Review `tasks/todo.md` and `tasks/lessons.md` at session start

## Stack
- Framework: Strands Agents
- Model: claude-opus-4-6
- UI: Streamlit (`app.py`)
- Python venv at `./venv`
- API key in `.env` (ANTHROPIC_API_KEY)

## Run the App
```bash
source venv/bin/activate
streamlit run app.py
```

## Project Structure
- `agents/` — specialist agents (cricket, football, chess, basketball) + router
- `tasks/` — todo.md (roadmap) and lessons.md (mistakes/patterns)
- `app.py` — Streamlit UI entry point