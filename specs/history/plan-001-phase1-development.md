# Development Plan: Todo In-Memory Python Console App (Phase I)

## Project Goal
Develop a fully functional command-line Todo application in Python that stores tasks in memory. The application implements all 5 basic CRUD operations (Add, Delete, Update, View, Mark Complete) as specified in the project Constitution.

---

## Technology Stack
| Component | Technology |
|-----------|------------|
| Language | Python 3.13+ |
| Package Manager | UV |
| AI Code Generation | Claude Code |
| Specification Framework | Spec-Kit Plus |
| Storage | In-Memory (List) |

---

## Architecture Overview

```
┌─────────────────────────────────────────────────────────┐
│                    main.py (CLI Layer)                  │
│  ┌─────────────┬─────────────┬─────────────┬──────────┐ │
│  │ print_menu  │ handle_add  │ handle_list │ handle_* │ │
│  └─────────────┴─────────────┴─────────────┴──────────┘ │
└────────────────────────┬────────────────────────────────┘
                         │ calls
                         ▼
┌─────────────────────────────────────────────────────────┐
│               manager.py (Business Logic)               │
│  ┌─────────────────────────────────────────────────────┐│
│  │                   TaskManager                       ││
│  │  - add_task()      - delete_task()                  ││
│  │  - get_tasks()     - toggle_task_status()           ││
│  │  - get_task_by_id() - update_task()                 ││
│  └─────────────────────────────────────────────────────┘│
└────────────────────────┬────────────────────────────────┘
                         │ uses
                         ▼
┌─────────────────────────────────────────────────────────┐
│                 models.py (Data Layer)                  │
│  ┌───────────────────┐  ┌─────────────────────────────┐ │
│  │   TaskStatus      │  │          Task               │ │
│  │   - PENDING       │  │  - id: int                  │ │
│  │   - COMPLETED     │  │  - title: str               │ │
│  └───────────────────┘  │  - description: str         │ │
│                         │  - status: TaskStatus       │ │
│                         │  - created_at: datetime     │ │
│                         └─────────────────────────────┘ │
└─────────────────────────────────────────────────────────┘
```

---

## Development Steps

### Step 1: Define Task Model ✅ COMPLETED
**File:** `src/models.py`

| Task | Status |
|------|--------|
| Create `TaskStatus` Enum (PENDING, COMPLETED) | ✅ Done |
| Create `Task` dataclass with id, title, description, status, created_at | ✅ Done |
| Add comprehensive docstrings | ✅ Done |

**Output:** `Task` class and `TaskStatus` enum ready for use.

---

### Step 2: Implement Storage ✅ COMPLETED
**File:** `src/manager.py`

| Task | Status |
|------|--------|
| Create `TaskManager` class | ✅ Done |
| Implement `_tasks: List[Task]` as in-memory storage | ✅ Done |
| Implement `_next_id: int` for auto-incrementing IDs | ✅ Done |

**Output:** `TaskManager` initialized with empty list and ID counter.

---

### Step 3: Develop Core Logic (CRUD) ✅ COMPLETED
**File:** `src/manager.py`

| Method | Spec Reference | Status |
|--------|----------------|--------|
| `add_task(title, description)` | spec-002 | ✅ Done |
| `get_tasks()` | spec-003 | ✅ Done |
| `get_task_by_id(task_id)` | spec-003 | ✅ Done |
| `update_task(task_id, title, description)` | spec-004 | ✅ Done |
| `delete_task(task_id)` | spec-005 | ✅ Done |
| `toggle_task_status(task_id)` | spec-006 | ✅ Done |

**Output:** All CRUD operations implemented with proper return types.

---

### Step 4: Build CLI Interaction Layer ✅ COMPLETED
**File:** `src/main.py`

| Function | Purpose | Status |
|----------|---------|--------|
| `print_menu()` | Display main menu | ✅ Done |
| `handle_add_task(manager)` | Add Task UI | ✅ Done |
| `handle_list_tasks(manager)` | List Tasks UI | ✅ Done |
| `handle_update_task(manager)` | Update Task UI | ✅ Done |
| `handle_delete_task(manager)` | Delete Task UI | ✅ Done |
| `handle_mark_complete(manager)` | Toggle Status UI | ✅ Done |

**Output:** Separate handler functions for each feature.

---

### Step 5: Integrate CLI with Core Logic ✅ COMPLETED
**File:** `src/main.py`

| Task | Status |
|------|--------|
| Handler functions call TaskManager methods | ✅ Done |
| User input is validated before passing to manager | ✅ Done |
| Results are formatted and displayed to user | ✅ Done |

**Output:** CLI layer properly integrated with business logic.

---

### Step 6: Main Application Loop ✅ COMPLETED
**File:** `src/main.py`

| Task | Status |
|------|--------|
| Implement `main()` function with infinite loop | ✅ Done |
| Display menu on each iteration | ✅ Done |
| Route user choice to appropriate handler | ✅ Done |
| Handle "Exit" option with `sys.exit(0)` | ✅ Done |
| Handle invalid menu options | ✅ Done |

**Output:** Fully functional main loop.

---

### Step 7: Basic Error Handling ✅ COMPLETED
**File:** `src/main.py`

| Error Case | Message | Status |
|------------|---------|--------|
| Empty title on Add | `"Error: Title cannot be empty."` | ✅ Done |
| Invalid task ID (non-numeric) | `"Error: Invalid input. Please enter a numeric ID."` | ✅ Done |
| Task not found | `"Error: Task not found."` | ✅ Done |
| Invalid menu option | `"Invalid option. Please try again."` | ✅ Done |

**Output:** All error cases handled with user-friendly messages per specs.

---

### Step 8: Unit and Integration Testing ✅ COMPLETED
**File:** `tests/`

| Test Module | Coverage | Status |
|-------------|----------|--------|
| `test_models.py` | Task, TaskStatus (7 tests) | ✅ Done |
| `test_manager.py` | TaskManager CRUD (23 tests) | ✅ Done |
| `test_integration.py` | Full workflows (7 tests) | ✅ Done |

**Test Results:** `37 passed in 0.23s`

**Output:** Comprehensive test suite validating all functionality.

---

## Deliverables Checklist

| Deliverable | Status |
|-------------|--------|
| `constitution.md` (Constitution file) | ✅ Done |
| `specs/history/` folder with specification files | ✅ Done (6 specs) |
| `/src` folder with Python source code | ✅ Done |
| `README.md` with setup instructions | ✅ Done |
| `CLAUDE.md` with Claude Code instructions | ✅ Done |
| Working console app: Add Task | ✅ Done |
| Working console app: List Tasks | ✅ Done |
| Working console app: Update Task | ✅ Done |
| Working console app: Delete Task | ✅ Done |
| Working console app: Mark Complete/Incomplete | ✅ Done |

---

## Current Status Summary

```
Phase I Progress: ████████████████████████ 100% Complete ✓
```

| Step | Status |
|------|--------|
| Step 1: Define Task Model | ✅ |
| Step 2: Implement Storage | ✅ |
| Step 3: Develop Core Logic | ✅ |
| Step 4: Build CLI Layer | ✅ |
| Step 5: Integrate CLI + Logic | ✅ |
| Step 6: Main Application Loop | ✅ |
| Step 7: Error Handling | ✅ |
| Step 8: Unit Testing | ✅ |

---

## 🎉 Phase I Complete!
All deliverables achieved. Ready for GitHub submission.
