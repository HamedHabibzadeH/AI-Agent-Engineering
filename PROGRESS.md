# AI Agent Engineering — Progress Tracker

**Last reviewed:** 2026-11-27  
**Program duration:** 16 weeks  
**Current position:** Week 02 — Day 01 (Final Practical Assessment Pending)  
**Next action:** Commit and push the completed Day 01 exercises, then complete the final practical assessment.

## Progress Tracking Rules

- Progress is measured by completed daily topics and verified deliverables, not study hours.
- The 16-week roadmap in `ROADMAP.md` remains the master curriculum.
- Debugging sessions and additional exercises must not change the planned learning sequence.
- Mark tasks completed only after implementation and verification.
- Update this file after each completed session.

## Status Legend

- [x] Completed and verified
- [ ] Pending or not yet verified

---

## Week 01 — Python Software Engineering

**Status:** All seven days of technical learning and assessment completed. Final Git delivery verification pending.

**Current milestone:** Technical assessment completed.

### Day 01 — Modules, Imports & Project Structure

- [x] Create the AI-Agent-Engineering repository.
- [x] Create the SimpleAgent project structure.
- [x] Implement calculator tools.
- [x] Organize Python modules and packages.
- [x] Implement the interactive command loop.

### Day 02 — OOP, Inheritance & Polymorphism

- [x] Implement the `BaseTool` class.
- [x] Implement tool subclasses.
- [x] Apply inheritance and polymorphism.
- [x] Understand abstract behavior using `NotImplementedError`.

### Day 03 — Dependency Injection & Tool Registry

- [x] Inject tool objects into `SimpleAgent`.
- [x] Implement a dynamic tool registry.
- [x] Implement tool descriptions and metadata.
- [x] Verify independent Agent state.
- [x] Implement calculation history.

### Day 04 — Type Hints, Dataclasses & Clean Code

- [x] Add Python type hints.
- [x] Create the `AgentRecord` dataclass.
- [x] Store structured history records.
- [x] Update history access to use object attributes.
- [x] Review code readability and organization.

### Day 05 — Exceptions, Logging & pytest

- [x] Understand `raise`, `try` and `except`.
- [x] Handle division-by-zero errors.
- [x] Configure Python logging.
- [x] Install and configure pytest.
- [x] Write automated calculator tests.
- [x] Test exception handling with `pytest.raises`.
- [x] Test history behavior.

### Day 06 — Testing, Refactoring & Git

- [x] Understand behavior-preserving refactoring.
- [x] Implement pytest fixtures.
- [x] Understand test isolation.
- [x] Test multiple operations and history records.
- [x] Measure tool execution time with `time.perf_counter()`.
- [x] Initialize `last_execution_time`.
- [x] Test execution-time tracking.
- [x] Use `try/finally` to record execution time on failure.
- [x] Verify that failed operations are not added to history.
- [x] Run automated tests successfully.
- [x] Commit and push Day 06 changes to GitHub.

### Day 07 — Final Assessment & Delivery

- [x] Review the complete SimpleAgent architecture.
- [x] Review and extend automated tests.
- [x] Verify all five calculator tools.
- [x] Verify invalid-action and division-by-zero behavior.
- [x] Verify history and execution-time tracking.
- [x] Implement parameterized pytest tests.
- [x] Test tool descriptions and discovery.
- [x] Run the complete pytest suite successfully.
- [x] Verify 13 passing tests.
- [x] Measure code coverage using pytest-cov.
- [x] Achieve 100% statement coverage for `core/agent.py`.
- [x] Achieve 95% overall statement coverage.
- [x] Review code quality and project structure.
- [x] Identify and remove the legacy `tools/calculator.py` module.
- [x] Prepare the dedicated SimpleAgent README.
- [x] Complete the technical assessment of Week 01.
- [ ] Verify the final Git staging area.
- [ ] Verify the final Week 01 commit and push.

---

## Week 02 — LLM Fundamentals & Prompt Engineering

**Status:** In progress.

**Current milestone:** Day 01 learning and practical exercises completed. Final practical assessment pending.

**Project directory:** `week-02-llm-fundamentals/`

### Day 01 — LLM Architecture & Fundamentals

#### LLM Fundamentals

- [x] Understand the role of LLMs in AI agent architectures.
- [x] Understand the difference between traditional agents and LLM-based agents.
- [x] Review the fundamental architecture of large language models.
- [x] Understand the autoregressive text generation process.
- [x] Review the roles of tokenization, embeddings and Transformer layers.
- [x] Understand next-token prediction.
- [x] Understand the difference between logits and probabilities.

#### Exercise 01 — Next-Token Prediction

**File:** `token_prediction.py`

- [x] Represent token probabilities using Python dictionaries.
- [x] Calculate the total probability.
- [x] Identify the token with the highest probability.
- [x] Implement basic Greedy Decoding.
- [x] Execute and verify the program.

#### Exercise 02 — Softmax

**File:** `softmax.py`

- [x] Understand the mathematical formulation of Softmax.
- [x] Convert logits into exponential values.
- [x] Normalize exponential values into probabilities.
- [x] Implement Softmax using Python's built-in `math` module.
- [x] Execute and verify the probability distribution.

#### Exercise 03 — Numerically Stable Softmax

**File:** `stable_softmax.py`

- [x] Understand numerical overflow in exponential calculations.
- [x] Understand the mathematical equivalence of standard and stable Softmax.
- [x] Subtract the maximum logit before exponentiation.
- [x] Implement Softmax as a reusable function.
- [x] Apply Python type hints.
- [x] Review function return values.
- [x] Test the implementation using large logits.
- [x] Verify that the probability distribution remains unchanged within numerical precision.

#### Exercise 04 — Token Sampling

**File:** `token_sampling.py`

- [x] Understand the difference between Greedy Decoding and Token Sampling.
- [x] Import the reusable Softmax function.
- [x] Extract tokens and probability weights from dictionaries.
- [x] Implement weighted random sampling using `random.choices()`.
- [x] Review the `if __name__ == "__main__":` pattern.
- [x] Execute and verify the sampling program.

#### Exercise 05 — Statistical Evaluation of Token Sampling

**File:** `sampling_evaluation.py`

- [x] Understand theoretical and empirical probabilities.
- [x] Initialize token counters using `dict.fromkeys()`.
- [x] Implement repeated token sampling.
- [x] Record token selection frequencies.
- [x] Calculate empirical probabilities using dictionary comprehension.
- [x] Compare theoretical and empirical probabilities.
- [x] Calculate absolute probability errors.
- [x] Display results using formatted F-strings.
- [x] Evaluate sampling with 100, 10,000 and 100,000 samples.
- [x] Understand the Law of Large Numbers.

#### Python Concepts Reviewed

- [x] Dictionaries.
- [x] Dictionary methods: `keys()`, `values()`, `items()` and `get()`.
- [x] Dictionary comprehensions.
- [x] Built-in functions: `max()`, `sum()`, `abs()` and `list()`.
- [x] Functions and return values.
- [x] Type hints.
- [x] Module imports.
- [x] Code reusability.
- [x] Main execution guard.
- [x] Loops and counters.
- [x] Weighted random sampling.
- [x] F-string formatting.

#### Final Assessment & Delivery

- [x] Complete the initial conceptual assessment.
- [x] Review incorrect conceptual answers.
- [x] Complete corrective exercises on Greedy Decoding and Token Sampling.
- [x] Correctly distinguish deterministic and probabilistic token selection.
- [ ] Complete the final practical assessment.
- [ ] Review and evaluate the final assessment code.
- [ ] Record the final assessment score.
- [ ] Commit and push the completed learning exercises.
- [ ] Commit and push the final assessment deliverables.

**Assessment results:**

- Initial conceptual assessment: 33/50 (66%).
- Corrective review: Completed.
- Greedy Decoding and Token Sampling corrective assessment: Passed.
- Final practical assessment: Pending.
- Final Day 01 score: Pending.

### Day 02 — Tokenization, Context Window & Temperature

- [ ] Complete planned learning topics.
- [ ] Complete practical exercises.
- [ ] Complete daily assessment.

### Day 03 — Prompt Engineering

- [ ] Complete planned learning topics.
- [ ] Complete practical exercises.
- [ ] Complete daily assessment.

### Day 04 — LLM API Integration

- [ ] Complete planned learning topics.
- [ ] Complete practical exercises.
- [ ] Complete daily assessment.

### Day 05 — Structured Outputs & JSON

- [ ] Complete planned learning topics.
- [ ] Complete practical exercises.
- [ ] Complete daily assessment.

### Day 06 — Error Handling & Response Evaluation

- [ ] Complete planned learning topics.
- [ ] Complete practical exercises.
- [ ] Complete daily assessment.

### Day 07 — Practical Project & Final Assessment

- [ ] Complete the Week 02 practical project.
- [ ] Complete the final technical assessment.
- [ ] Prepare project documentation.
- [ ] Commit and push final deliverables.

---

## Weeks 01–16 — Master Roadmap

- [ ] Week 01 — Python Software Engineering (Technical assessment completed; final Git verification pending)
- [ ] Week 02 — LLM Fundamentals & Prompt Engineering (In progress)
- [ ] Week 03 — Tool Calling & Agent Loop
- [ ] Week 04 — RAG, Embeddings & Memory
- [ ] Week 05 — OpenAI Agents SDK
- [ ] Week 06 — Multi-Agent Systems
- [ ] Week 07 — LangGraph
- [ ] Week 08 — MCP, Evaluation & Human-in-the-Loop
- [ ] Week 09 — FastAPI
- [ ] Week 10 — PostgreSQL & Vector Search
- [ ] Week 11 — Docker, Deployment & CI/CD
- [ ] Week 12 — Security, Testing & Observability
- [ ] Week 13 — Final Project Architecture & Design
- [ ] Week 14 — Final Project Implementation
- [ ] Week 15 — Final Project Evaluation & Deployment
- [ ] Week 16 — Portfolio, Documentation & Interview Preparation

**Capstone:** Industrial Monitoring Multi-Agent System

---

## Project Status

**Repository:** https://github.com/HamedHabibzadeH/AI-Agent-Engineering

**Development environment:** Windows, VS Code, Python 3.10, pytest, pytest-cov, Git/GitHub

### Project 01 — SimpleAgent

**Directory:** `week-01-python-engineering/simple_agent/`

**Technical status:** Completed.

**Implemented features:**

- Modular calculator tools: Add, Subtract, Multiply, Divide, Power
- Object-oriented tool architecture
- Inheritance and polymorphism
- Dependency injection and dynamic tool registry
- Tool descriptions and discovery
- Structured execution history with dataclasses
- Exception handling
- Logging
- Execution-time measurement
- Automated and parameterized pytest tests

#### Verified Test Results

**Date:** 2026-11-04

**Test command:**

`python -m pytest tests/ -q`

**Result:** 13 passed in 0.04s.

**Coverage command:**

`python -m pytest tests/ -v --cov=core --cov=tools --cov-report=term-missing`

| Module             | Statement Coverage |
| ------------------ | -----------------: |
| core/agent.py      |               100% |
| core/models.py     |               100% |
| tools/base_tool.py |                88% |
| Total              |                95% |

**Remaining uncovered statements:** 4 statements in `tools/base_tool.py`.

**Technical assessment:** Completed. Automated regression tests pass, and the core agent implementation has full statement coverage. Statement coverage does not guarantee full branch or behavioral coverage.

### Project 02 — LLM Fundamentals

**Directory:** `week-02-llm-fundamentals/`

**Technical status:** In progress.

**Completed scripts:**

| File                     | Purpose                         | Status    |
| ------------------------ | ------------------------------- | --------- |
| `token_prediction.py`    | Greedy next-token prediction    | Completed |
| `softmax.py`             | Standard Softmax implementation | Completed |
| `stable_softmax.py`      | Numerically stable Softmax      | Completed |
| `token_sampling.py`      | Weighted random token selection | Completed |
| `sampling_evaluation.py` | Statistical sampling evaluation | Completed |
| `final_assessment.py`    | Day 01 practical assessment     | Pending   |

**Implemented features:**

- Basic next-token prediction.
- Logit-to-probability conversion.
- Numerically stable Softmax.
- Reusable probability calculation functions.
- Greedy token selection.
- Weighted random token sampling.
- Statistical evaluation of token selection.
- Theoretical and empirical probability comparison.
- Absolute error calculation.

**Implementation scope:** These exercises simulate fundamental token selection mechanisms using predefined logits. They do not yet integrate a real LLM or an external LLM API.

#### Verified Softmax Results

**Input logits:**

| Token  | Logit |
| ------ | ----: |
| Paris  |   4.2 |
| Lyon   |   1.5 |
| London |  -0.8 |
| Berlin |   0.3 |

**Calculated probabilities:**

| Token  |  Probability |
| ------ | -----------: |
| Paris  | 0.9139219243 |
| Lyon   | 0.0614205915 |
| London | 0.0061579575 |
| Berlin | 0.0184995267 |

**Total probability:** 1.0 within floating-point precision.

**Numerical stability verification:** The stable Softmax implementation was successfully executed using logits shifted by 1000, producing the same probability distribution within numerical precision without overflow.

#### Verified Token Sampling Results

**Number of samples:** 10,000

| Token  | Count | Theoretical | Empirical | Absolute Error |
| ------ | ----: | ----------: | --------: | -------------: |
| Paris  |  9116 |      0.9139 |    0.9116 |         0.0023 |
| Lyon   |   629 |      0.0614 |    0.0629 |         0.0015 |
| London |    53 |      0.0062 |    0.0053 |         0.0009 |
| Berlin |   202 |      0.0185 |    0.0202 |         0.0017 |
| Total  | 10000 |      1.0000 |    1.0000 |              — |

**Verification note:** The Berlin probability and error were calculated from the reported token count.

**Additional experiments:**

- Sampling with 100 observations.
- Sampling with 10,000 observations.
- Sampling with 100,000 observations.

The additional experiments were completed and compared by the learner. Their individual numerical outputs were not recorded.

**Conclusion:** The recorded sampling results demonstrate that empirical token selection frequencies are close to the theoretical probability distribution. Individual sampling results vary because of randomness.

---

## Git Status

### Week 01

- Day 06 changes: committed and pushed.
- Day 07 technical deliverables: completed locally.
- Final Day 07 commit and push: verification pending.
- Dedicated SimpleAgent README: prepared.
- Legacy `tools/calculator.py`: removed.
- Coverage-generated `.coverage` file: must remain excluded from version control.

### Week 02

- Day 01 learning exercises: completed locally.
- Five educational Python scripts: completed.
- Progress tracker: updated.
- Day 01 learning exercises commit and push: pending.
- Day 01 final practical assessment: pending.
- Final Day 01 delivery: pending.

---

## Session Handoff

**Current position:** Week 02 — Day 01, Final Practical Assessment.

**Completed milestone:** LLM fundamentals, Softmax, numerical stability, Greedy Decoding, Token Sampling and statistical evaluation.

**Immediate action:** Commit and push the five completed educational scripts and the updated `PROGRESS.md`.

### Next Session — Final Practical Assessment

**File:** `week-02-llm-fundamentals/final_assessment.py`

**Input logits:**

| Token      | Logit |
| ---------- | ----: |
| Python     |   3.5 |
| Java       |   2.1 |
| C++        |   1.8 |
| JavaScript |   2.7 |

**Required tasks:**

1. Import the reusable Softmax function.
2. Calculate the token probability distribution.
3. Implement Greedy Decoding.
4. Perform 5,000 weighted random token selections.
5. Calculate empirical probabilities.
6. Calculate absolute probability errors.
7. Display theoretical probabilities, empirical probabilities and errors in a formatted table.

**Assessment criteria:**

| Criterion                 | Points |
| ------------------------- | -----: |
| Softmax reusability       |      5 |
| Greedy Decoding           |      5 |
| Token Sampling            |     10 |
| Statistical calculations  |     10 |
| Code readability          |     10 |
| Code structure and naming |     10 |
| Total                     |     50 |

**Resume instruction:** Complete the practical assessment independently, submit the code and terminal output for evaluation, record the final score, and commit the final deliverables.

**Next milestone:** Complete Day 01 before starting Day 02 — Tokenization, Context Window & Temperature.

**When finishing a session:**

1. Update completed tasks and verification results.
2. Update the review date and next action.
3. Commit and push `PROGRESS.md` to GitHub.

**Curriculum continuity:** The master 16-week roadmap remains unchanged.
