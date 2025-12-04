# 📋 The Evolution of Todo

![Python 3.13+](https://img.shields.io/badge/Python-3.13+-blue.svg)
![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)
![Tests: 37 Passed](https://img.shields.io/badge/Tests-37%20Passed-brightgreen.svg)
![Phase: I](https://img.shields.io/badge/Phase-I-orange.svg)

> A Spec-Driven Development (SDD) journey from a simple CLI to a distributed cloud-native AI system.

## 🎯 Project Overview

This project simulates the real-world evolution of software, starting from a simple CLI tool and progressively transforming into a sophisticated, distributed cloud-native AI system. Built using **Spec-Driven Development** with **Claude Code** and **Spec-Kit Plus**.

## 🚀 Phase I: Todo In-Memory Python Console App

A fully functional command-line Todo application that manages tasks in memory.

### ✨ Features

| Feature | Description |
|---------|-------------|
| ➕ **Add Task** | Create new tasks with title and description |
| 📋 **View Tasks** | List all tasks with status indicators |
| ✏️ **Update Task** | Modify title or description of existing tasks |
| 🗑️ **Delete Task** | Remove tasks permanently |
| ✅ **Mark Complete** | Toggle task completion status |

---

## 📦 Prerequisites

| Requirement | Version | Installation Link |
|-------------|---------|-------------------|
| **Python** | 3.13+ | [python.org](https://python.org/downloads/) |
| **uv** | Latest | [uv documentation](https://docs.astral.sh/uv/) |

### Installing `uv` (Universal Python Package Manager)

<details>
<summary><strong>🪟 Windows (PowerShell)</strong></summary>

```powershell
# Using pip
pip install uv

# Or using pipx (recommended)
pipx install uv

# Or using Scoop
scoop install uv
```
</details>

<details>
<summary><strong>🐧 Linux / 🍎 macOS</strong></summary>

```bash
# Using curl (recommended)
curl -LsSf https://astral.sh/uv/install.sh | sh

# Or using pip
pip install uv

# Or using Homebrew (macOS)
brew install uv
```
</details>

---

## ⚡ Quick Start

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/MohammadNoman/Hackathon-II-Phase-I-Todo-In-Memory-Python-Console-App.git
cd Hackathon-II-Phase-I-Todo-In-Memory-Python-Console-App
```

### 2️⃣ Install Dependencies

```bash
uv sync
```

### 3️⃣ Run the Application

```bash
# Using uv (recommended)
uv run src/main.py

# Or using Python directly (after uv sync creates .venv)
# Windows
.venv\Scripts\python src/main.py

# Linux/macOS
.venv/bin/python src/main.py
```

### 4️⃣ Run Tests

```bash
uv run pytest
```

---

## 📁 Project Structure

```
📦 Hackathon-II-Phase-I-Todo-In-Memory-Python-Console-App
├── 📜 Constitution          # Project governance & vision
├── 📜 CLAUDE.md             # AI agent instructions
├── 📜 README.md             # This file
├── 📜 CONTRIBUTING.md       # Development workflow guide
├── 📜 LICENSE               # MIT License
├── 📜 pyproject.toml        # Python project configuration
├── 📜 uv.lock               # Dependency lock file
│
├── 📂 specs/                # Specification files (SDD)
│   └── 📂 history/          # All spec versions
│       ├── plan-001-*.md    # Development plans
│       ├── spec-001-*.md    # Phase overview spec
│       ├── spec-002-*.md    # Add Task spec
│       ├── spec-003-*.md    # View Tasks spec
│       ├── spec-004-*.md    # Update Task spec
│       ├── spec-005-*.md    # Delete Task spec
│       ├── spec-006-*.md    # Mark Complete spec
│       └── task-001-*.md    # TDD Testing tasks
│
├── 📂 src/                  # Source code
│   ├── __init__.py
│   ├── main.py              # CLI entry point
│   ├── manager.py           # TaskManager business logic
│   └── models.py            # Task data model
│
└── 📂 tests/                # Test suite
    ├── __init__.py
    ├── test_models.py       # Model unit tests
    ├── test_manager.py      # Manager unit tests
    └── test_integration.py  # Integration tests
```

---

## 🔄 Spec-Driven Development (SDD) Workflow

This project follows a strict SDD approach:

```mermaid
flowchart LR
    A[📝 Write Spec] --> B[🤖 Generate Code]
    B --> C[👀 Review & Refine]
    C --> D[✅ Test & Validate]
    D --> E{Meets Spec?}
    E -->|No| A
    E -->|Yes| F[📦 Commit]
```

### Key Principles

1. **📝 Spec First** - All features start with a specification
2. **🤖 AI-Assisted** - Use Claude Code to generate implementations
3. **✅ Test-Driven** - Every spec has corresponding tests
4. **📚 Documentation** - Code is self-documenting with specs as reference

---

## 🧪 Test Coverage

| Test File | Tests | Description |
|-----------|-------|-------------|
| `test_models.py` | 7 | Task & TaskStatus model tests |
| `test_manager.py` | 23 | TaskManager CRUD operation tests |
| `test_integration.py` | 7 | End-to-end workflow tests |
| **Total** | **37** | All passing ✅ |

---

## 🛣️ Roadmap

| Phase | Description | Status |
|-------|-------------|--------|
| **I** | In-Memory Python Console App | ✅ Complete |
| **II** | File-Based Persistence | 🔜 Planned |
| **III** | Database Integration | 🔜 Planned |
| **IV** | REST API | 🔜 Planned |
| **V** | Cloud-Native Deployment | 🔜 Planned |
| **VI** | AI-Powered Features | 🔜 Planned |

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🤝 Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) for our development workflow and guidelines.

---

<p align="center">
  <strong>Built with ❤️ using Spec-Driven Development</strong><br>
  <em>Claude Code + Spec-Kit Plus</em>
</p>
