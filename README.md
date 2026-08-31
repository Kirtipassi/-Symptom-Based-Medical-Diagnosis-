# Medical Diagnosis Knowledge-Based System — Knowledge Repository

**Name:** Kirti
**Enrollment No:** 10101012023
**CSE 2 (2027)**
**Experiment 3 — Knowledge Repository for a Real-World Business System**

---

## Overview

This repository is the public knowledge repository for the **Symptom-Based Medical Diagnosis System**, a knowledge-based expert system built across Experiment 1 (Knowledge Base Design) and Experiment 2 (Knowledge Resolution / Inference Engine). It documents how the system is structured, how it reasons, and the rules and terminology that drive it — so anyone (a reviewer, a new developer, or a user) can understand the system without reading the raw Python source.

## What This System Does

Given a set of reported symptoms, the system reasons over a stored knowledge base of diseases and production rules to return a **ranked, explained diagnosis** — mimicking how a clinician forms a differential diagnosis, but through explicit, auditable rules rather than a black-box model.

## System Components

| Component | File | Role |
|---|---|---|
| **Knowledge Base** | `knowledge_base.py` | Stores symptoms (facts), disease frames, and auto-generated production rules |
| **Inference Engine** | `inference_engine.py` | Performs forward chaining over the knowledge base to diagnose a specific case |

## Knowledge Representation Scheme

A **hybrid representation** combining three classical AI techniques:
- **Semantic dictionary** of 35 symptoms (atomic facts, tagged by category)
- **Frame-based representation** of 15 diseases (slots: key symptoms, common symptoms, risk factors, severity, description, recommendation)
- **Production rules** (15 total) linking symptom patterns to candidate diagnoses, weighted by confidence

## Repository Structure

```
├── README.md              → Overview of the system (this file)
├── process-flows.md        → Step-by-step reasoning workflow (input → diagnosis → explanation)
├── business-rules.md       → Rules governing rule-firing, scoring, and diagnosis ranking
├── glossary.md             → Key knowledge-engineering terms used in the system
└── faq.md                  → Common questions about how/why the system behaves as it does
```

## How to Navigate

Start with `process-flows.md` to see *how a diagnosis is produced end-to-end*, then `business-rules.md` to understand the *scoring and conflict-resolution logic*, and use `glossary.md` / `faq.md` as quick references.
