"""
KNN (K-Nearest Neighbors) Classifier
=====================================
Classifies a disease based on the patient's symptom vector.

How it works:
  1. Represent each disease as a binary vector over all symptoms
  2. Represent patient input as a binary vector
  3. Compute Euclidean distance between patient and each disease
  4. The k diseases with smallest distance are the "nearest neighbors"
  5. The disease with the most votes (shortest distance) is the prediction
"""

import math
from data.dataset import SYMPTOMS, DISEASES


def build_disease_vector(disease: dict) -> list[int]:
    """Convert a disease's symptom list into a binary vector over all symptoms."""
    return [1 if s in disease["symptoms"] else 0 for s in SYMPTOMS]


def build_patient_vector(selected_symptoms: list[str]) -> list[int]:
    """Convert patient's selected symptoms into a binary vector."""
    return [1 if s in selected_symptoms else 0 for s in SYMPTOMS]


def euclidean_distance(vec_a: list[int], vec_b: list[int]) -> float:
    """Calculate Euclidean distance between two binary vectors."""
    return math.sqrt(sum((a - b) ** 2 for a, b in zip(vec_a, vec_b)))


def cosine_similarity(vec_a: list[int], vec_b: list[int]) -> float:
    """Calculate cosine similarity (used for confidence score)."""
    dot = sum(a * b for a, b in zip(vec_a, vec_b))
    mag_a = math.sqrt(sum(a ** 2 for a in vec_a))
    mag_b = math.sqrt(sum(b ** 2 for b in vec_b))
    if mag_a == 0 or mag_b == 0:
        return 0.0
    return dot / (mag_a * mag_b)


def knn_classify(selected_symptoms: list[str], k: int = 3) -> dict:
    """
    Run KNN classification on selected symptoms.

    Args:
        selected_symptoms: list of symptom keys selected by patient
        k: number of nearest neighbors to consider

    Returns:
        dict with prediction, confidence, top_k matches, and ranked list
    """
    if not selected_symptoms:
        return {"error": "No symptoms selected"}

    patient_vec = build_patient_vector(selected_symptoms)

    # Compute distance from patient to every disease
    results = []
    for disease in DISEASES:
        disease_vec = build_disease_vector(disease)
        dist = euclidean_distance(patient_vec, disease_vec)
        sim = cosine_similarity(patient_vec, disease_vec)
        matched = [s for s in disease["symptoms"] if s in selected_symptoms]
        missing = [s for s in disease["symptoms"] if s not in selected_symptoms]

        results.append({
            "disease": disease["name"],
            "severity": disease["severity"],
            "color": disease["color"],
            "description": disease["description"],
            "advice": disease["advice"],
            "all_symptoms": disease["symptoms"],
            "matched_symptoms": matched,
            "missing_symptoms": missing,
            "distance": round(dist, 4),
            "similarity": round(sim * 100, 1),
            "match_pct": round(len(matched) / len(disease["symptoms"]) * 100, 1),
        })

    # Sort by distance (ascending = closest match)
    results.sort(key=lambda x: x["distance"])

    # Top-k neighbors
    top_k = results[:k]

    # Confidence based on top match similarity
    top = results[0]
    confidence = top["similarity"]

    # Build step-by-step log for report
    steps = []
    steps.append(f"Patient symptom vector built: {sum(patient_vec)} active symptoms out of {len(SYMPTOMS)}")
    steps.append(f"Computing Euclidean distance to all {len(DISEASES)} diseases...")
    for i, r in enumerate(results[:5]):
        steps.append(f"  [{i+1}] {r['disease']}: distance={r['distance']}, matched={len(r['matched_symptoms'])}/{len(r['all_symptoms'])}")
    steps.append(f"Top-{k} nearest neighbors: {[r['disease'] for r in top_k]}")
    steps.append(f"Prediction: {top['disease']} (confidence: {confidence}%)")

    return {
        "prediction": top,
        "top_k": top_k,
        "ranked": results[:5],
        "k": k,
        "confidence": confidence,
        "steps": steps,
        "patient_symptoms": selected_symptoms,
    }
