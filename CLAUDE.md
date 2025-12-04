# CLAUDE.md - AI Agent Instructions

> **Purpose**: This file provides instructions for AI agents (Claude Code, Gemini, GitHub Copilot, etc.) to understand and work with this project.

---

## 🏃 Build & Run Commands

### Cross-Platform Commands

| Command | Description |
|---------|-------------|
| `uv sync` | Install all dependencies |
| `uv run src/main.py` | Run the Todo console app |
| `uv run pytest` | Run all tests |
| `uv run pytest -v` | Run tests with verbose output |
| `uv run pytest --tb=short` | Run tests with short traceback |

### Alternative (After `uv sync`)

**Windows (PowerShell):**
```powershell
.\.venv\Scripts\python.exe src\main.py
```

**Linux/macOS:**
```bash
./.venv/bin/python src/main.py
```

---

## 📐 Code Style & Guidelines

### Language & Version
- **Python**: 3.13+
- **Package Manager**: uv

### Type Hints
```python
# ✅ Required - All functions must have type hints
def add_task(title: str, description: str = "") -> Task:
    pass

# ❌ Avoid - No type hints
def add_task(title, description=""):
    pass
```

### Docstrings (Google Style)
```python
def update_task(task_id: int, title: Optional[str] = None) -> Optional[Task]:
    """
    Update a task's title and/or description.

    Args:
        task_id: The ID of the task to update.
        title: New title (None to keep current).

    Returns:
        The updated Task object if found, None otherwise.

    Raises:
        ValueError: If task_id is negative.
    """
    pass
```

### Formatting
- Follow **PEP 8**
- Use 4 spaces for indentation
- Maximum line length: 88 characters (Black formatter compatible)
- Use double quotes for strings

### Error Handling
```python
# ✅ User-friendly error messages
print("Error: Task not found.")
print("Error: Invalid input. Please enter a numeric ID.")

# ❌ Avoid technical/cryptic errors  
print(f"KeyError: {e}")
```

### Architecture
```
┌─────────────────────────────────────────┐
│              CLI (main.py)              │  ◄── User Interface
│         Handles input/output            │
└────────────────────┬────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────┐
│         TaskManager (manager.py)        │  ◄── Business Logic
│         CRUD operations                 │
└────────────────────┬────────────────────┘
                     │
                     ▼
┌─────────────────────────────────────────┐
│         Data Models (models.py)         │  ◄── Data Structures
│         Task, TaskStatus                │
└─────────────────────────────────────────┘
```

---

## 📋 Workflow (Spec-Driven Development)

### Before Coding Any Feature:

1. **📖 Read Spec**: Check `specs/history/` for the relevant specification
2. **📝 Update Spec**: If requirements change, update the spec *first*
3. **💻 Implement**: Write code to satisfy the specification
4. **✅ Verify**: Run `uv run pytest` to ensure tests pass
5. **🔍 Review**: Check code against spec acceptance criteria

### Spec File Naming Convention

```
specs/history/
├── plan-XXX-*.md      # Development plans
├── spec-XXX-*.md      # Feature specifications
└── task-XXX-*.md      # Implementation tasks
```

### Example Workflow

```bash
# 1. Read the spec
cat specs/history/spec-002-add-task.md

# 2. Implement the feature in src/

# 3. Run tests
uv run pytest tests/test_manager.py::TestAddTask -v

# 4. Verify all tests pass
uv run pytest
```

---

## 📁 Project Structure Reference

```
/
├── Constitution           # Project vision & principles
├── CLAUDE.md              # This file (AI instructions)
├── README.md              # User documentation
├── CONTRIBUTING.md        # Development workflow
├── LICENSE                # MIT License
├── pyproject.toml         # Python project config
├── uv.lock                # Locked dependencies
│
├── specs/history/         # Specifications (SDD)
│   ├── spec-001-*.md      # Phase overview
│   ├── spec-002-*.md      # Add Task
│   ├── spec-003-*.md      # View Tasks
│   ├── spec-004-*.md      # Update Task
│   ├── spec-005-*.md      # Delete Task
│   └── spec-006-*.md      # Mark Complete
│
├── src/                   # Source code
│   ├── __init__.py
│   ├── main.py            # CLI entry point
│   ├── manager.py         # Business logic
│   └── models.py          # Data models
│
└── tests/                 # Test suite
    ├── __init__.py
    ├── test_models.py
    ├── test_manager.py
    └── test_integration.py
```

---

## ⚠️ Important Notes for AI Agents

1. **Never modify specs without explicit instruction**
2. **Always run tests after code changes**
3. **Keep CLI layer separate from business logic**
4. **Use existing patterns in the codebase**
5. **Check that new code has corresponding spec references in docstrings**

---

## 🔗 Quick Reference

| Resource | Location |
|----------|----------|
| Project Vision | `Constitution` |
| Feature Specs | `specs/history/` |
| Source Code | `src/` |
| Test Suite | `tests/` |
| Dependencies | `pyproject.toml` |
