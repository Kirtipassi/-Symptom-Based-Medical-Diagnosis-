# Glossary

| Term | Definition |
|---|---|
| **Knowledge Base** | The stored collection of facts (symptoms), structured objects (disease frames), and rules that the system reasons over |
| **Knowledge Resolution** | The process of applying stored rules to a specific case (a patient's reported symptoms) to reach a conclusion |
| **Forward Chaining** | A data-driven inference strategy: reasoning starts from known facts and moves forward through rules to derive conclusions |
| **Backward Chaining** | The opposite strategy — starting from a hypothesized conclusion and working backward to check if evidence supports it (not used in this system) |
| **Frame** | A structured representation of an object (here, a disease) with named slots such as key_symptoms, severity, and recommendation |
| **Production Rule** | An IF–THEN rule: IF a minimum number of key symptoms are present, THEN a disease becomes a candidate diagnosis |
| **Key Symptoms** | The strongest, most indicative symptoms of a disease; weighted more heavily (70%) in scoring |
| **Common Symptoms** | Supporting symptoms that add weaker evidence (30% weighting) toward a diagnosis |
| **min_key_matches** | The minimum number of key symptoms that must be present for a rule to fire |
| **Confidence Weight** | A severity-derived multiplier (0.6–0.9) applied to a rule's raw score |
| **Match Score** | The final computed score for a candidate diagnosis, combining key/common symptom ratios and confidence weight |
| **Conflict Set** | The set of all rules that fire simultaneously for a given set of reported symptoms |
| **Conflict Resolution** | The process of deciding which firing rule(s) to present, and in what order, when multiple rules fire |
| **Close Alternative** | A candidate diagnosis whose match score is within 0.1 of the top-ranked diagnosis |
| **Explanation Facility** | The part of the system that reports which symptoms matched and why, making the reasoning process auditable rather than a black box |
| **Diagnostic Reasoning Trace** | The full printed output showing every candidate, its matched symptoms, severity, and recommendation |
