# AI Agent Engineering — Progress Tracker

**Last updated:** 2026-12-02  
**Duration:** 16 weeks / 112 planned days  
**Current position:** Week 02 — Day 02 (Git delivery pending)  
**Next lesson:** Week 02 — Day 03 — Prompt Engineering  
**Learning progress:** 9/112 days (8.0%)

**Repository:** [AI-Agent-Engineering](https://github.com/HamedHabibzadeH/AI-Agent-Engineering)

## 1. Tracking Rules

- Follow the fixed curriculum in `ROADMAP.md`.
- Measure progress by completed topics and deliverables, not study hours.
- Mark each topic and day after completion.
- Record skipped assessments separately.
- Update this file and GitHub after each session.
- Additional exercises and debugging must not change the roadmap.

---

## 2. Master Roadmap

- [x] Week 01 — Python Software Engineering
- [x] Week 02 — LLM Fundamentals & Prompt Engineering
- [x] Week 03 — Tool Calling & Agent Loop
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

## 3. Weekly & Daily Progress

### Week 01 — Python Software Engineering

**Learning progress:** 7/7 days — 100%  
**Project:** SimpleAgent  
**Directory:** `week-01-python-engineering/simple_agent/`

- [x] **Day 01 — Modules, Imports & Project Structure**
  - [x] Repository and project structure
  - [x] Python modules and packages
  - [x] Calculator tools
  - [x] Interactive command loop

- [x] **Day 02 — OOP, Inheritance & Polymorphism**
  - [x] Classes and objects
  - [x] BaseTool and tool subclasses
  - [x] Inheritance and polymorphism
  - [x] NotImplementedError

- [x] **Day 03 — Dependency Injection & Tool Registry**
  - [x] Dependency injection
  - [x] Dynamic tool registry
  - [x] Tool descriptions and discovery
  - [x] Agent state and history

- [x] **Day 04 — Type Hints, Dataclasses & Clean Code**
  - [x] Python type hints
  - [x] AgentRecord dataclass
  - [x] Structured history
  - [x] Code readability

- [x] **Day 05 — Exceptions, Logging & pytest**
  - [x] Exception handling
  - [x] Logging
  - [x] pytest fundamentals
  - [x] Automated tests

- [x] **Day 06 — Testing, Refactoring & Git**
  - [x] Refactoring
  - [x] pytest fixtures and test isolation
  - [x] Execution-time measurement
  - [x] Error and history testing
  - [x] Git commit and push

- [x] **Day 07 — Final Assessment & Delivery**
  - [x] Architecture review
  - [x] Parameterized tests
  - [x] Tool discovery tests
  - [x] Test coverage analysis
  - [x] Legacy code removal
  - [x] Project README
  - [x] Technical assessment

**Verified results:**

| Metric                     | Result |
| -------------------------- | -----: |
| Passing tests              |  13/13 |
| Overall statement coverage |    95% |
| core/agent.py              |   100% |
| core/models.py             |   100% |
| tools/base_tool.py         |    88% |

**Delivery:**

- [x] Technical implementation
- [x] Project documentation

---

### Week 02 — LLM Fundamentals & Prompt Engineering

**Learning progress:** 2/7 days — 28.6%  
**Status:** In progress  
**Directory:** `week-02-llm-fundamentals/`

- [x] **Day 01 — LLM Architecture & Fundamentals**
  - [x] Traditional agents vs. LLM-based agents
  - [x] LLM architecture and Transformers
  - [x] Autoregressive text generation
  - [x] Next-token prediction
  - [x] Logits and probabilities
  - [x] Greedy Decoding
  - [x] Softmax
  - [x] Numerically stable Softmax
  - [x] Weighted random sampling
  - [x] Statistical evaluation
  - [x] Theoretical vs. empirical probabilities
  - [x] Conceptual assessment and corrective review

  **Implemented files:**
  - `token_prediction.py`
  - `softmax.py`
  - `stable_softmax.py`
  - `token_sampling.py`
  - `sampling_evaluation.py`

  **Assessment:**
  - Initial conceptual score: 33/50 (66%)
  - Corrective assessment: Passed
  - Final practical assessment: Skipped
  - Final practical score: Not available

- [x] **Day 02 — Tokenization, Context Window & Temperature**
  - [x] Tokenization fundamentals
  - [x] Vocabulary and token IDs
  - [x] Encoding and decoding
  - [x] Real tokenization with tiktoken
  - [x] Context window
  - [x] Token budget management
  - [x] Conversation history truncation
  - [x] Temperature and probability scaling
  - [x] Temperature Sampling
  - [x] Top-k Sampling
  - [x] Top-p / Nucleus Sampling
  - [x] Cumulative probability
  - [x] Probability renormalization
  - [x] Statistical sampling evaluation
  - [x] Sampling methods comparison
  - [x] Dependency management

  **Implemented files:**
  - `tokenizer.py`
  - `real_tokenizer.py`
  - `context_window.py`
  - `temperature.py`
  - `temperature_sampling.py`
  - `top_k_sampling.py`
  - `top_p_sampling.py`
  - `sampling_comparison.py`
  - `requirements.txt`

  **Verified results:**

  | Experiment                   | Result    |
  | ---------------------------- | --------- |
  | Token encoding/decoding      | Passed    |
  | Context budget management    | Passed    |
  | Temperature Sampling         | Completed |
  | Top-k Sampling               | Passed    |
  | Top-p Sampling               | Passed    |
  | Sampling comparison          | Passed    |
  | Top-k maximum absolute error | 0.0011    |
  | Top-p maximum absolute error | 0.0054    |

  **Verification note:** Main execution scenarios completed. Full edge-case testing has not been verified.

- [x] **Day 03 — Prompt Engineering**
  - [x] Learning topics
  - [x] Practical exercises
  - [x] Daily assessment
  - [x] Git delivery

- [ ] **Day 04 — LLM API Integration**
  - [x] API Fundamentals
  - [x] API Key & Authentication
  - [x] Environment Variables & Security
  - [x] SDK Integration
  - [x] First LLM API Request
  - [x] Response Parsing
  - [x] Conversation History Integration
  - [x] Token Usage & API Cost
  - [x] Practical Integration & Testing
  - [x] Git Delivery

Project: LLM Engineering Assistant
Provider: Google Gemini

- [ ] **Day 05 — Structured Outputs & JSON**
  - [ ] Learning topics
  - [ ] Practical exercises
  - [ ] Daily assessment
  - [ ] Git delivery

- [ ] **Day 06 — Error Handling & Response Evaluation**
  - [ ] Learning topics
  - [ ] Practical exercises
  - [ ] Daily assessment
  - [ ] Git delivery

- [ ] **Day 07 — Practical Project & Final Assessment**
  - [ ] Weekly practical project
  - [ ] Technical assessment
  - [ ] Testing and verification
  - [ ] Project documentation
  - [ ] Final Git delivery

---

## 4. Project Summary

| Project                                  | Week  | Status      |
| ---------------------------------------- | ----- | ----------- |
| SimpleAgent                              | 01    | Completed   |
| LLM Fundamentals                         | 02    | In progress |
| Industrial Monitoring Multi-Agent System | 13–15 | Pending     |

**Development environment:**

- Windows / VS Code
- Python 3.10
- Git / GitHub
- pytest / pytest-cov
- tiktoken

**Current implementation scope:** Educational simulations of LLM token selection using predefined logits, plus real tokenization with tiktoken. Real LLM API integration is pending.

---

## 5. Git Delivery

- [x] Week 01 — Day 06 commit and push
- [ ] Week 01 — Final delivery verification
- [x] Week 02 — Day 01 local commit
- [x] Week 02 — Day 02 initial Git checkpoint (learner confirmed)
- [ ] Verify previous commits on GitHub
- [ ] Week 02 — Day 02 final commit and push

**Repository branch:** `main`

---

## 6. Session Handoff

**Last completed lesson:** Week 02 — Day 02

**Immediate action:** Commit and push the final Day 02 scripts and updated progress tracker.

**Next lesson:** Week 02 — Day 03 — Prompt Engineering

**End-of-session checklist:**

- [ ] Mark completed learning topics.
- [ ] Record exercise and assessment results.
- [ ] Update daily and weekly progress.
- [ ] Update the review date.
- [ ] Specify the next lesson.
- [ ] Commit and push changes.

**Curriculum continuity:** The original 16-week roadmap remains unchanged.
