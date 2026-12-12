# AI Agent Engineering — Progress Tracker

**Last updated:** 2026-12-13  
**Duration:** 16 weeks / 112 planned days  
**Current position:** Week 02 — Day 05 (paused)  
**Next lesson:** Resume Week 02 — Day 05 — Structured Outputs & JSON  
**Learning progress:** 11/112 days (9.82%)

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
- [ ] Week 02 — LLM Fundamentals & Prompt Engineering
- [ ] Week 03 — AI Agents & Agent Frameworks
- [ ] Week 04 — RAG, Multi-Agent & MCP
- [ ] Week 05 — Production AI Engineering
- [ ] Week 06 — Advanced RAG & Memory
- [ ] Week 07 — Advanced Multi-Agent & LangGraph
- [ ] Week 08 — Advanced MCP & Agent SDKs
- [ ] Week 09 — Advanced Backend Engineering
- [ ] Week 10 — Local LLM & Model Optimization
- [ ] Week 11 — Deployment & DevOps
- [ ] Week 12 — Production Quality & LLMOps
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

**Learning progress:** 4/7 days — 57.14%  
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
  - [ ] Final assessment (skipped by learner)
  - [x] Git delivery

- [x] **Day 04 — LLM API Integration**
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

- [ ] **Day 05 — Structured Outputs & JSON (paused)**
  - [x] Initial SensorData and FaultAnalysis schema design
  - [x] Package import and module execution resolved (learner confirmed)
  - [ ] Confirm final schema validation and analyzer constructor implementation
  - [ ] Implement build_prompt and analyze with structured Gemini output
  - [ ] Integrate main.py, test and deliver to GitHub

  **Project:** Industrial Fault Analyzer (`week-02-llm-fundamentals/industrial_fault_analyzer/`)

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

### Week 03 — AI Agents & Agent Frameworks

**Project:** Industrial AI Diagnostic Agent

- [ ] Day 01 — Function Calling — tool schemas and execution
- [ ] Day 02 — Agent Architecture — agent loop, planning, registry, state and stop conditions
- [ ] Day 03 — LangChain — models, messages, prompts and tools
- [ ] Day 04 — LangGraph Fundamentals — nodes, edges, state and execution
- [ ] Day 05 — LangGraph Workflows — conditional routing, memory and checkpointing
- [ ] Day 06 — Agent SDKs — Google ADK, OpenAI Agents SDK overview and handoffs
- [ ] Day 07 — Project Integration — testing, debugging, documentation and GitHub

### Week 04 — RAG, Multi-Agent & MCP

**Project:** Multi-Agent Knowledge Assistant

- [ ] Day 01 — Embeddings — semantic search and cosine similarity
- [ ] Day 02 — Vector Databases — Chroma, FAISS, indexing and metadata
- [ ] Day 03 — RAG Architecture — document loading, chunking, retrieval and generation
- [ ] Day 04 — Agentic RAG — citations and initial evaluation
- [ ] Day 05 — Multi-Agent Systems — supervisor, specialized agents and orchestration
- [ ] Day 06 — MCP & A2A — client/server, tools, resources and A2A introduction
- [ ] Day 07 — Project Integration — testing and GitHub

### Week 05 — Production AI Engineering

**Project:** Industrial AI Intelligence Platform

- [ ] Day 01 — FastAPI — REST endpoints, Swagger and request/response
- [ ] Day 02 — Async Programming — AsyncIO, concurrency and streaming
- [ ] Day 03 — Database Engineering — SQL, PostgreSQL, CRUD and persistent memory
- [ ] Day 04 — Docker — images, containers, Dockerfile and Compose
- [ ] Day 05 — Evaluation & LLMOps — pytest, RAG/agent evaluation and tracing
- [ ] Day 06 — Security & Deployment — prompt injection, guardrails, authentication and introductory CI/CD
- [ ] Day 07 — Portfolio & Interview — README, architecture, demo and technical interview

---

## 4. Project Summary

| Project                                  | Week  | Status      |
| ---------------------------------------- | ----- | ----------- |
| SimpleAgent                              | 01    | Completed   |
| LLM Fundamentals / LLM Engineering Assistant | 02 | Days 1–4 completed |
| Industrial Fault Analyzer | 02 | Paused |
| Industrial AI Diagnostic Agent | 03 | Planned |
| Multi-Agent Knowledge Assistant | 04 | Planned |
| Industrial AI Intelligence Platform | 05 | Planned |
| Industrial Monitoring Multi-Agent System | 13–16 | Pending     |

**Development environment:**

- Windows / VS Code
- Python 3.10
- Git / GitHub
- pytest / pytest-cov
- tiktoken

**Current implementation scope:** Educational simulations of LLM token selection using predefined logits, plus real tokenization with tiktoken. Gemini API integration, conversation history and token usage completed; structured-output analyzer in progress.

---

## 5. Git Delivery

- [x] Week 01 — Day 06 commit and push
- [ ] Week 01 — Final delivery verification
- [x] Week 02 — Day 01 local commit
- [x] Week 02 — Day 02 initial Git checkpoint (learner confirmed)
- [ ] Verify previous commits on GitHub
- [x] Week 02 — Day 02 final commit and push (learner confirmed)
- [x] Week 02 — Day 03 Git delivery (learner confirmed)
- [x] Week 02 — Day 04 Git delivery (learner confirmed)
- [ ] Roadmap V2.0 documentation commit and push

**Repository branch:** `main`

---

## 6. Session Handoff

**Last completed lesson:** Week 02 — Day 04

**Immediate action:** Update roadmap documentation; when training resumes, confirm analyzer.py constructor, implement build_prompt() and analyze(), then integrate main.py and test.

**Next lesson:** Resume Week 02 — Day 05 — Structured Outputs & JSON

**End-of-session checklist:**

- [ ] Mark completed learning topics.
- [ ] Record exercise and assessment results.
- [ ] Update daily and weekly progress.
- [ ] Update the review date.
- [ ] Specify the next lesson.
- [ ] Commit and push changes.

**Curriculum continuity:** Roadmap V2.0 approved; Weeks 1–2 unchanged, Weeks 3–5 prioritized for job readiness. Remote Git delivery has not been independently verified.
