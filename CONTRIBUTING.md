# 🤝 Contributing to The Evolution of Todo

Thank you for your interest in contributing! This document outlines our **Spec-Driven Development (SDD)** workflow.

---

## 📋 Development Workflow

### 1. Understand the Project

Before contributing, read:
- [`Constitution`](./Constitution) - Project vision and principles
- [`CLAUDE.md`](./CLAUDE.md) - Build commands and code style
- [`specs/history/`](./specs/history/) - All feature specifications

### 2. The SDD Process

```
┌─────────────────────────────────────────────────────────────────┐
│                    SPEC-DRIVEN DEVELOPMENT                       │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│   1. SPECIFY  ──►  2. GENERATE  ──►  3. REVIEW  ──►  4. TEST    │
│        │               │                │               │        │
│        ▼               ▼                ▼               ▼        │
│   Write spec      Use Claude      Human review     Run pytest   │
│   in specs/       to generate     and refine       to validate  │
│   history/        initial code    the code         against spec │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## 📝 Creating a New Feature

### Step 1: Write the Specification

Create a new spec file in `specs/history/`:

```markdown
# Spec XXX: Feature Name

## 1. Overview
Brief description of what this feature does.

## 2. User Story
As a [role], I want [feature] so that [benefit].

## 3. Acceptance Criteria
- [ ] Criterion 1
- [ ] Criterion 2
- [ ] Criterion 3

## 4. Technical Details
Implementation notes, constraints, and requirements.

## 5. Edge Cases
- Edge case 1: Expected behavior
- Edge case 2: Expected behavior

## 6. Error Handling
- Error scenario 1: Expected message
- Error scenario 2: Expected message
```

### Step 2: Generate Code with AI

Use Claude Code to implement the specification:

```
> Read spec-XXX-feature-name.md and implement the feature following our code style guidelines.
```

### Step 3: Review and Refine

- Ensure code follows PEP 8
- Verify type hints are complete
- Check docstrings are Google-style
- Confirm modular architecture

### Step 4: Write Tests

Create test cases that validate the spec:

```python
"""
Test Suite: Feature Name

Spec Reference: spec-XXX-feature-name.md
"""

class TestFeatureName:
    """Tests for [Feature Name]"""

    def test_acceptance_criterion_1(self):
        """Spec 3.1: [Criterion description]"""
        # Test implementation
        pass
```

### Step 5: Run Tests

```bash
uv run pytest -v
```

---

## 🧾 Commit Message Format

Follow conventional commits:

```
<type>(<scope>): <subject>

[optional body]

[optional footer]
```

### Types

| Type | Description |
|------|-------------|
| `feat` | New feature |
| `fix` | Bug fix |
| `spec` | Specification change |
| `test` | Adding/updating tests |
| `docs` | Documentation |
| `refactor` | Code refactoring |
| `style` | Formatting, no logic change |
| `chore` | Maintenance tasks |

### Examples

```
feat(manager): add task deletion functionality

Implements spec-005-delete-task.md

- Add delete_task method to TaskManager
- Handle invalid ID gracefully
- Update tests for deletion

Closes #5
```

```
spec(add-task): update title validation rules

- Title cannot be empty or whitespace-only
- Maximum length is 100 characters
```

---

## 🔍 Code Style Guidelines

### Python

- **Version**: Python 3.13+
- **Type Hints**: Required for all functions
- **Docstrings**: Google-style format
- **Formatting**: PEP 8 compliant

### Example

```python
def calculate_total(items: List[Item], discount: float = 0.0) -> float:
    """
    Calculate the total price of items with optional discount.

    Args:
        items: List of Item objects to sum.
        discount: Percentage discount to apply (0.0 to 1.0).

    Returns:
        The total price after discount.

    Raises:
        ValueError: If discount is not between 0.0 and 1.0.
    """
    if not 0.0 <= discount <= 1.0:
        raise ValueError("Discount must be between 0.0 and 1.0")
    
    subtotal = sum(item.price for item in items)
    return subtotal * (1 - discount)
```

---

## 🏗️ Project Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                         ARCHITECTURE                             │
├─────────────────────────────────────────────────────────────────┤
│                                                                  │
│                        ┌─────────────┐                          │
│                        │   main.py   │  ◄── CLI Layer           │
│                        │   (View)    │      User I/O            │
│                        └──────┬──────┘                          │
│                               │                                  │
│                               ▼                                  │
│                        ┌─────────────┐                          │
│                        │ manager.py  │  ◄── Business Logic      │
│                        │ (Controller)│      CRUD Operations     │
│                        └──────┬──────┘                          │
│                               │                                  │
│                               ▼                                  │
│                        ┌─────────────┐                          │
│                        │  models.py  │  ◄── Data Models         │
│                        │   (Model)   │      Task, TaskStatus    │
│                        └─────────────┘                          │
│                                                                  │
└─────────────────────────────────────────────────────────────────┘
```

---

## ✅ Pull Request Checklist

Before submitting a PR:

- [ ] Spec file created/updated in `specs/history/`
- [ ] Code follows style guidelines
- [ ] All tests pass (`uv run pytest`)
- [ ] New tests added for new functionality
- [ ] Documentation updated if needed
- [ ] Commit messages follow convention

---

## 🆘 Getting Help

- Review existing specs in `specs/history/`
- Check `CLAUDE.md` for build/run commands
- Read the `Constitution` for project principles

---

<p align="center">
  <em>Happy coding! 🚀</em>
</p>
