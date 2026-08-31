"""
Medical Diagnosis Knowledge Base
=================================
Experiment 1 — Design and construct a knowledge base for a large,
complex real-world problem: symptom-based medical diagnosis.

Knowledge representation scheme (hybrid):
  1. SYMPTOMS       -> a semantic dictionary of atomic facts (leaf nodes)
  2. DISEASES       -> frame-based representation (slots: symptoms,
                        risk_factors, severity, description, advice)
  3. RULES          -> production rules (IF <symptom set> THEN <disease>)
                        used later by the inference/resolution engine
                        built in Experiment 2.

This file only defines and organizes knowledge (Experiment 1's job).
No reasoning/inference logic lives here — that belongs to Experiment 2.
"""

# ---------------------------------------------------------------------
# 1. SYMPTOM DICTIONARY
# Each symptom is an atomic fact the user/patient can report.
# Categorizing them makes the KB easier to browse and extend.
# ---------------------------------------------------------------------
SYMPTOMS = {
    "fever":               {"category": "general"},
    "fatigue":              {"category": "general"},
    "body_ache":            {"category": "general"},
    "chills":               {"category": "general"},
    "night_sweats":          {"category": "general"},
    "weight_loss":           {"category": "general"},
    "cough":                {"category": "respiratory"},
    "dry_cough":             {"category": "respiratory"},
    "productive_cough":       {"category": "respiratory"},
    "sore_throat":           {"category": "respiratory"},
    "runny_nose":            {"category": "respiratory"},
    "sneezing":              {"category": "respiratory"},
    "shortness_of_breath":     {"category": "respiratory"},
    "chest_pain":            {"category": "respiratory"},
    "wheezing":              {"category": "respiratory"},
    "loss_of_smell":          {"category": "respiratory"},
    "nausea":               {"category": "gastro"},
    "vomiting":              {"category": "gastro"},
    "diarrhea":              {"category": "gastro"},
    "abdominal_pain":         {"category": "gastro"},
    "loss_of_appetite":        {"category": "gastro"},
    "headache":              {"category": "neuro"},
    "severe_headache":         {"category": "neuro"},
    "sensitivity_to_light":     {"category": "neuro"},
    "dizziness":             {"category": "neuro"},
    "blurred_vision":          {"category": "neuro"},
    "skin_rash":             {"category": "skin"},
    "itchy_skin":            {"category": "skin"},
    "red_spots":             {"category": "skin"},
    "joint_pain":            {"category": "musculoskeletal"},
    "muscle_pain":           {"category": "musculoskeletal"},
    "excessive_thirst":        {"category": "metabolic"},
    "frequent_urination":       {"category": "metabolic"},
    "increased_hunger":        {"category": "metabolic"},
    "high_blood_pressure_reading": {"category": "cardio"},
}

# ---------------------------------------------------------------------
# 2. DISEASE FRAMES
# Each disease is a "frame" with slots describing everything the KB
# knows about it. symptoms are split into:
#   - key_symptoms:  strongly indicative (carry more weight)
#   - common_symptoms: supporting evidence
# ---------------------------------------------------------------------
DISEASES = {
    "common_cold": {
        "display_name": "Common Cold",
        "category": "respiratory",
        "key_symptoms": ["runny_nose", "sneezing", "sore_throat"],
        "common_symptoms": ["cough", "fatigue", "headache"],
        "risk_factors": ["seasonal_change", "close_contact_with_infected"],
        "severity": "low",
        "description": "A mild viral infection of the upper respiratory tract.",
        "recommendation": "Rest, fluids, OTC symptom relief. See a doctor if symptoms exceed 10 days.",
    },
    "influenza": {
        "display_name": "Influenza (Flu)",
        "category": "respiratory",
        "key_symptoms": ["fever", "body_ache", "chills", "fatigue"],
        "common_symptoms": ["dry_cough", "sore_throat", "headache"],
        "risk_factors": ["seasonal_change", "weak_immunity", "no_flu_vaccine"],
        "severity": "moderate",
        "description": "A contagious viral respiratory illness, more severe than a cold.",
        "recommendation": "Rest, antivirals if caught early, consult a doctor if breathing difficulty occurs.",
    },
    "covid_19": {
        "display_name": "COVID-19",
        "category": "respiratory",
        "key_symptoms": ["fever", "dry_cough", "loss_of_smell", "fatigue"],
        "common_symptoms": ["sore_throat", "shortness_of_breath", "body_ache"],
        "risk_factors": ["contact_with_positive_case", "no_vaccination", "comorbidities"],
        "severity": "moderate_to_high",
        "description": "Viral respiratory illness caused by SARS-CoV-2, ranges from mild to severe.",
        "recommendation": "Isolate, test to confirm, seek emergency care if shortness of breath worsens.",
    },
    "malaria": {
        "display_name": "Malaria",
        "category": "vector_borne",
        "key_symptoms": ["fever", "chills", "night_sweats"],
        "common_symptoms": ["headache", "nausea", "vomiting", "fatigue"],
        "risk_factors": ["mosquito_exposure", "travel_to_endemic_area", "stagnant_water_nearby"],
        "severity": "high",
        "description": "A mosquito-borne parasitic disease causing cyclical fevers.",
        "recommendation": "Blood test (RDT/microscopy) urgently, requires antimalarial treatment.",
    },
    "dengue": {
        "display_name": "Dengue Fever",
        "category": "vector_borne",
        "key_symptoms": ["fever", "severe_headache", "joint_pain", "muscle_pain"],
        "common_symptoms": ["skin_rash", "nausea", "sensitivity_to_light"],
        "risk_factors": ["mosquito_exposure", "urban_residence", "rainy_season"],
        "severity": "high",
        "description": "A mosquito-borne viral infection, sometimes called 'breakbone fever'.",
        "recommendation": "Monitor platelet count, stay hydrated, seek care if bleeding/severe pain occurs.",
    },
    "typhoid": {
        "display_name": "Typhoid Fever",
        "category": "bacterial",
        "key_symptoms": ["fever", "abdominal_pain", "loss_of_appetite"],
        "common_symptoms": ["headache", "fatigue", "diarrhea"],
        "risk_factors": ["contaminated_food_or_water", "poor_sanitation"],
        "severity": "moderate_to_high",
        "description": "A bacterial infection (Salmonella typhi) spread via contaminated food/water.",
        "recommendation": "Blood culture test, antibiotics, maintain hydration.",
    },
    "migraine": {
        "display_name": "Migraine",
        "category": "neurological",
        "key_symptoms": ["severe_headache", "sensitivity_to_light", "nausea"],
        "common_symptoms": ["blurred_vision", "dizziness"],
        "risk_factors": ["stress", "irregular_sleep", "family_history"],
        "severity": "moderate",
        "description": "A neurological condition causing intense, often one-sided headaches.",
        "recommendation": "Rest in a dark quiet room, pain relief, identify and avoid triggers.",
    },
    "diabetes_type2": {
        "display_name": "Type 2 Diabetes",
        "category": "metabolic",
        "key_symptoms": ["excessive_thirst", "frequent_urination", "increased_hunger"],
        "common_symptoms": ["fatigue", "blurred_vision", "weight_loss"],
        "risk_factors": ["obesity", "sedentary_lifestyle", "family_history"],
        "severity": "chronic",
        "description": "A chronic metabolic disorder causing high blood sugar levels.",
        "recommendation": "Blood glucose test (fasting/HbA1c), lifestyle changes, endocrinologist consult.",
    },
    "hypertension": {
        "display_name": "Hypertension",
        "category": "cardiovascular",
        "key_symptoms": ["high_blood_pressure_reading", "headache"],
        "common_symptoms": ["dizziness", "blurred_vision", "chest_pain"],
        "risk_factors": ["high_salt_diet", "obesity", "stress", "family_history"],
        "severity": "chronic",
        "description": "Persistently elevated blood pressure, often called the 'silent killer'.",
        "recommendation": "Regular BP monitoring, salt reduction, medication as prescribed.",
    },
    "asthma": {
        "display_name": "Asthma",
        "category": "respiratory",
        "key_symptoms": ["wheezing", "shortness_of_breath", "chest_pain"],
        "common_symptoms": ["cough", "dry_cough"],
        "risk_factors": ["allergens", "family_history", "air_pollution"],
        "severity": "chronic",
        "description": "A chronic condition causing narrowing and inflammation of airways.",
        "recommendation": "Inhaler/bronchodilator, avoid triggers, pulmonologist follow-up.",
    },
    "pneumonia": {
        "display_name": "Pneumonia",
        "category": "respiratory",
        "key_symptoms": ["fever", "productive_cough", "chest_pain", "shortness_of_breath"],
        "common_symptoms": ["chills", "fatigue"],
        "risk_factors": ["weak_immunity", "recent_flu_or_cold", "smoking"],
        "severity": "high",
        "description": "Infection causing inflammation of the air sacs in one or both lungs.",
        "recommendation": "Chest X-ray, antibiotics if bacterial, hospitalization if severe.",
    },
    "tuberculosis": {
        "display_name": "Tuberculosis (TB)",
        "category": "bacterial",
        "key_symptoms": ["productive_cough", "night_sweats", "weight_loss"],
        "common_symptoms": ["fever", "fatigue", "chest_pain"],
        "risk_factors": ["close_contact_with_tb_patient", "weak_immunity", "malnutrition"],
        "severity": "high",
        "description": "A serious bacterial infection primarily affecting the lungs, caused by M. tuberculosis.",
        "recommendation": "Sputum test/chest X-ray, long-course antibiotic therapy under supervision.",
    },
    "chickenpox": {
        "display_name": "Chickenpox",
        "category": "viral",
        "key_symptoms": ["skin_rash", "itchy_skin", "red_spots"],
        "common_symptoms": ["fever", "fatigue"],
        "risk_factors": ["no_vaccination", "close_contact_with_infected"],
        "severity": "low_to_moderate",
        "description": "A highly contagious viral infection causing an itchy, blister-like rash.",
        "recommendation": "Isolate, antihistamines for itching, avoid scratching to prevent scarring.",
    },
    "food_poisoning": {
        "display_name": "Food Poisoning",
        "category": "gastro",
        "key_symptoms": ["nausea", "vomiting", "diarrhea", "abdominal_pain"],
        "common_symptoms": ["fever", "fatigue"],
        "risk_factors": ["contaminated_food", "eating_outdoors", "expired_food"],
        "severity": "moderate",
        "description": "Illness caused by consuming contaminated food or water.",
        "recommendation": "Hydration/ORS, rest, seek care if symptoms persist over 2 days.",
    },
    "allergic_rhinitis": {
        "display_name": "Allergic Rhinitis",
        "category": "respiratory",
        "key_symptoms": ["sneezing", "runny_nose", "itchy_skin"],
        "common_symptoms": ["headache", "sensitivity_to_light"],
        "risk_factors": ["pollen_exposure", "dust_exposure", "family_history_of_allergies"],
        "severity": "low",
        "description": "An allergic reaction causing inflammation of the nasal passages.",
        "recommendation": "Antihistamines, avoid known allergens, consult allergist for persistent cases.",
    },
}

# ---------------------------------------------------------------------
# 3. PRODUCTION RULES
# Format: IF (patient reports these key symptoms, with support from
# common symptoms) THEN (candidate diagnosis, with a confidence weight).
# The resolution/inference engine (Experiment 2) will consume this list.
# ---------------------------------------------------------------------
RULES = [
    {
        "rule_id": f"R{i+1:02d}",
        "disease": disease_id,
        "if_key_symptoms": data["key_symptoms"],
        "if_common_symptoms": data["common_symptoms"],
        "min_key_matches": max(2, len(data["key_symptoms"]) - 1),
        "then_diagnosis": data["display_name"],
        "confidence_weight": {
            "low": 0.6, "low_to_moderate": 0.65, "moderate": 0.75,
            "moderate_to_high": 0.85, "high": 0.9, "chronic": 0.7,
        }[data["severity"]],
    }
    for i, (disease_id, data) in enumerate(DISEASES.items())
]


def kb_summary():
    """Quick sanity check of the knowledge base contents/structure."""
    print(f"Symptoms defined : {len(SYMPTOMS)}")
    print(f"Diseases defined : {len(DISEASES)}")
    print(f"Rules generated  : {len(RULES)}")
    print()
    for r in RULES:
        print(f"{r['rule_id']}: IF >= {r['min_key_matches']} of {r['if_key_symptoms']} "
              f"THEN {r['then_diagnosis']} (confidence {r['confidence_weight']})")


if __name__ == "__main__":
    kb_summary()
