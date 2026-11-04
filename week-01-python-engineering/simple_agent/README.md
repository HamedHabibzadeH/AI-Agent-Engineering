# SimpleAgent — Week 01

## Overview

SimpleAgent is a modular Python application developed during Week 01 of the AI Agent Engineering program.

The project demonstrates essential Python software engineering practices and provides a foundation for building more advanced AI agents.

## Features

- Five calculator tools: addition, subtraction, multiplication, division, and exponentiation.
- Object-oriented tool architecture with inheritance and polymorphism.
- Dependency injection through a configurable tool registry.
- Tool discovery and descriptions.
- Execution history stored using dataclasses.
- Execution-time measurement and logging.
- Exception handling for invalid actions and division by zero.
- Automated tests using pytest.

## Project Structure

```text
simple_agent/
├── main.py
├── core/
│   ├── __init__.py
│   ├── agent.py
│   └── models.py
├── tools/
│   ├── __init__.py
│   └── base_tool.py
├── tests/
│   └── test_agent.py
└── README.md
```

## Requirements

- Python 3.10+
- pytest
- pytest-cov (optional, for coverage reports)

## Installation and Usage

From the `simple_agent` directory, install the test dependencies:

```bash
python -m pip install pytest pytest-cov
```

Run the interactive agent:

```bash
python main.py
```

The agent supports calculator operations and commands such as `help`, `history`, and `exit`.

## Testing

Run the automated tests:

```bash
python -m pytest tests/ -q
```

Generate a coverage report:

```bash
python -m pytest tests/ --cov=core --cov=tools --cov-report=term-missing
```

## Test Results

- 13 tests passed.
- 95% total statement coverage.
- 100% statement coverage for `core/agent.py`.

These results reflect the Week 01 final assessment.

## Learning Outcomes

This project demonstrates Python modules, OOP, inheritance, polymorphism, dependency injection, type hints, dataclasses, exception handling, logging, automated testing, and Git-based version control.
