# Frequently Asked Questions (FAQ)

### 1. Why did the system return "no matching diagnosis found"?
This happens when no rule's `min_key_matches` threshold was met by the reported symptoms. Try reporting more symptoms, or check spelling against the known symptom list in `knowledge_base.SYMPTOMS`.

### 2. Why did two diseases show up as candidates for the same symptoms?
This is a **conflict set** — more than one rule fired because the symptoms overlap between diseases (e.g., fever is a key symptom for both Malaria and Dengue). The system resolves this by ranking candidates via `match_score`.

### 3. Why was one disease ranked above another with similar symptoms?
Ranking is based on `match_score`, which weights key symptom matches (70%) more heavily than common symptom matches (30%), then scales by the disease's severity-based confidence weight. A disease with a higher proportion of matched key symptoms and higher severity confidence ranks higher.

### 4. What does "close alternative" mean in the output?
It means a candidate's `match_score` was within 0.1 of the top-ranked diagnosis — the system flags these so the differential isn't discarded, similar to how a clinician would keep more than one possibility in mind.

### 5. I entered a symptom but it was ignored — why?
Symptoms must exactly match an entry in the `SYMPTOMS` dictionary (in `underscore_case`, e.g. `night_sweats`). Unrecognized symptoms are stripped out with a warning rather than causing an error.

### 6. Why does confidence weight vary between diseases?
Confidence weight is derived from each disease's stored **severity** (low = 0.6 up to high = 0.9, chronic = 0.7). More severe/urgent diseases carry a higher base confidence when their rule fires.

### 7. Can the system diagnose something not in its knowledge base?
No — the system can only reason over the 15 diseases and 35 symptoms defined in Layer 1 and Layer 2 of the knowledge base. It has no knowledge outside what's explicitly encoded there.

### 8. Why does the system use forward chaining instead of backward chaining?
Forward chaining fits this use case because the input is a set of observed facts (symptoms), and the goal is to see what conclusions follow — rather than starting with a guessed diagnosis and checking if evidence supports it.

### 9. What happens if I run the program with no input at all?
Pressing Enter with no symptoms triggers `run_demo()`, which runs a set of built-in demo cases through the same diagnosis and explanation pipeline, useful for quick testing.
