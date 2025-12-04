# Task: Create Unit Tests with TDD Approach

## Overview
Implement comprehensive unit tests for the Todo Console App following Test-Driven Development (TDD) principles. Each checkpoint validates a specific component of the application against its specification.

---

## TDD Workflow Reminder
```
1. Write a failing test (RED)
2. Write minimal code to pass (GREEN) - Already done in our case
3. Refactor if needed (REFACTOR)
4. Verify test passes ✓
```

Since we already have the implementation, we will write tests to **validate** the existing code against specifications.

---

## Task Breakdown

### Task 1: Setup Test Environment
**Priority:** High | **Estimated Time:** 5 min

| # | Action | Command/File | Checkpoint |
|---|--------|--------------|------------|
| 1.1 | Create `tests/` directory | `mkdir tests` | ☐ Directory exists |
| 1.2 | Create `tests/__init__.py` | Empty file | ☐ File exists |
| 1.3 | Create `pyproject.toml` for UV | Configure pytest | ☐ File exists |
| 1.4 | Install pytest | `uv add pytest --dev` | ☐ pytest installed |

**Checkpoint 1:** Run `uv run pytest --version` → Should show pytest version

---

### Task 2: Test Task Model (models.py)
**Priority:** High | **Estimated Time:** 10 min
**Spec Reference:** spec-002-add-task.md (Section 4.1 Data Model)

| # | Test Case | Expected Result | Checkpoint |
|---|-----------|-----------------|------------|
| 2.1 | Test TaskStatus enum has PENDING value | `TaskStatus.PENDING.value == "PENDING"` | ☐ Pass |
| 2.2 | Test TaskStatus enum has COMPLETED value | `TaskStatus.COMPLETED.value == "COMPLETED"` | ☐ Pass |
| 2.3 | Test Task dataclass creation | All fields populated correctly | ☐ Pass |
| 2.4 | Test Task with all required fields | No exceptions raised | ☐ Pass |

**Checkpoint 2:** Run `uv run pytest tests/test_models.py -v` → All tests pass

---

### Task 3: Test TaskManager - Add Task (manager.py)
**Priority:** High | **Estimated Time:** 15 min
**Spec Reference:** spec-002-add-task.md

| # | Test Case | Scenario | Checkpoint |
|---|-----------|----------|------------|
| 3.1 | Add task with title and description | Full details | ☐ Pass |
| 3.2 | Add task with title only | Empty description | ☐ Pass |
| 3.3 | Verify auto-incrementing ID | Add 3 tasks, IDs = 1,2,3 | ☐ Pass |
| 3.4 | Verify default status is PENDING | New task status check | ☐ Pass |
| 3.5 | Verify created_at timestamp | Not None, is datetime | ☐ Pass |

**Checkpoint 3:** Run `uv run pytest tests/test_manager.py::TestAddTask -v` → All tests pass

---

### Task 4: Test TaskManager - Get Tasks (manager.py)
**Priority:** High | **Estimated Time:** 10 min
**Spec Reference:** spec-003-view-tasks.md

| # | Test Case | Scenario | Checkpoint |
|---|-----------|----------|------------|
| 4.1 | Get tasks from empty list | Returns empty list | ☐ Pass |
| 4.2 | Get tasks after adding one | Returns list with 1 task | ☐ Pass |
| 4.3 | Get tasks after adding multiple | Returns all tasks | ☐ Pass |
| 4.4 | Get task by valid ID | Returns correct task | ☐ Pass |
| 4.5 | Get task by invalid ID | Returns None | ☐ Pass |

**Checkpoint 4:** Run `uv run pytest tests/test_manager.py::TestGetTasks -v` → All tests pass

---

### Task 5: Test TaskManager - Update Task (manager.py)
**Priority:** High | **Estimated Time:** 15 min
**Spec Reference:** spec-004-update-task.md

| # | Test Case | Scenario | Checkpoint |
|---|-----------|----------|------------|
| 5.1 | Update title only | Description unchanged | ☐ Pass |
| 5.2 | Update description only | Title unchanged | ☐ Pass |
| 5.3 | Update both title and description | Both changed | ☐ Pass |
| 5.4 | Update with None values | Original values retained | ☐ Pass |
| 5.5 | Update non-existent task | Returns None | ☐ Pass |

**Checkpoint 5:** Run `uv run pytest tests/test_manager.py::TestUpdateTask -v` → All tests pass

---

### Task 6: Test TaskManager - Delete Task (manager.py)
**Priority:** High | **Estimated Time:** 10 min
**Spec Reference:** spec-005-delete-task.md

| # | Test Case | Scenario | Checkpoint |
|---|-----------|----------|------------|
| 6.1 | Delete existing task | Returns True, task removed | ☐ Pass |
| 6.2 | Delete non-existent task | Returns False | ☐ Pass |
| 6.3 | Delete and verify removal | Task not in list | ☐ Pass |
| 6.4 | Delete already deleted task | Returns False | ☐ Pass |

**Checkpoint 6:** Run `uv run pytest tests/test_manager.py::TestDeleteTask -v` → All tests pass

---

### Task 7: Test TaskManager - Toggle Status (manager.py)
**Priority:** High | **Estimated Time:** 10 min
**Spec Reference:** spec-006-mark-complete.md

| # | Test Case | Scenario | Checkpoint |
|---|-----------|----------|------------|
| 7.1 | Toggle PENDING to COMPLETED | Status changes, returns "completed" | ☐ Pass |
| 7.2 | Toggle COMPLETED to PENDING | Status changes, returns "incomplete" | ☐ Pass |
| 7.3 | Toggle non-existent task | Returns (None, None) | ☐ Pass |
| 7.4 | Double toggle returns to original | PENDING → COMPLETED → PENDING | ☐ Pass |

**Checkpoint 7:** Run `uv run pytest tests/test_manager.py::TestToggleStatus -v` → All tests pass

---

### Task 8: Integration Test - Full Workflow
**Priority:** Medium | **Estimated Time:** 15 min
**Spec Reference:** All specs

| # | Test Case | Scenario | Checkpoint |
|---|-----------|----------|------------|
| 8.1 | Add → List → Verify | Task appears in list | ☐ Pass |
| 8.2 | Add → Update → Verify | Changes reflected | ☐ Pass |
| 8.3 | Add → Complete → Verify | Status updated | ☐ Pass |
| 8.4 | Add → Delete → Verify | Task removed | ☐ Pass |
| 8.5 | Full CRUD cycle | All operations work together | ☐ Pass |

**Checkpoint 8:** Run `uv run pytest tests/test_integration.py -v` → All tests pass

---

## Final Checkpoint: Full Test Suite

```bash
uv run pytest tests/ -v --tb=short
```

**Expected Result:**
- All tests pass (0 failures)
- Coverage for models.py, manager.py
- No errors or warnings

---

## Progress Tracker

| Task | Description | Status |
|------|-------------|--------|
| Task 1 | Setup Test Environment | ✅ Done |
| Task 2 | Test Task Model | ✅ Done |
| Task 3 | Test Add Task | ✅ Done |
| Task 4 | Test Get Tasks | ✅ Done |
| Task 5 | Test Update Task | ✅ Done |
| Task 6 | Test Delete Task | ✅ Done |
| Task 7 | Test Toggle Status | ✅ Done |
| Task 8 | Integration Tests | ✅ Done |

---

## Test Results (Final)
```
======================================== 37 passed in 0.23s ========================================
```

---

## Completion Criteria
- [x] All 8 tasks completed
- [x] All checkpoints verified
- [x] `uv run pytest tests/ -v` shows 100% pass rate
- [x] Plan updated to show Step 8 as ✅ Done
