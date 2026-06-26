"""
Cure Me — Flask Backend
========================
All algorithm logic runs here internally.
The API returns clean, patient-friendly data only.
No algorithm names are exposed in the response.
"""

from flask import Flask, render_template, request, jsonify
from algorithms.knn import knn_classify
from algorithms.tree_search import run_tree_search
from algorithms.pathfinding import find_hospitals
from data.dataset import SYMPTOMS, SYMPTOM_LABELS, DISEASES, DOCTORS, HOSPITALS, OBSTACLES, GRID_SIZE

app = Flask(__name__)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/api/symptoms", methods=["GET"])
def get_symptoms():
    from data.dataset import SYMPTOM_GROUPS
    return jsonify({"symptoms": SYMPTOMS, "labels": SYMPTOM_LABELS, "groups": SYMPTOM_GROUPS})


@app.route("/api/diagnose", methods=["POST"])
def diagnose():
    """
    Runs KNN + BFS/DFS internally.
    Returns only patient-friendly diagnosis info — no algorithm names in response.
    """
    data = request.get_json()
    if not data or "symptoms" not in data:
        return jsonify({"error": "No symptoms provided"}), 400

    selected = data.get("symptoms", [])
    if len(selected) < 2:
        return jsonify({"error": "Please select at least 2 symptoms"}), 400

    # ── Internal algorithm calls (not exposed to user) ──────────────────
    knn_result = knn_classify(selected, k=3)
    run_tree_search(selected)   # BFS + DFS run internally for analysis
    # ────────────────────────────────────────────────────────────────────

    pred = knn_result["prediction"]

    # Return only clean, patient-facing data
    return jsonify({
        "status": "success",
        "disease": pred["disease"],
        "severity": pred["severity"],
        "color": pred["color"],
        "description": pred["description"],
        "advice": pred["advice"],
        "specialty": pred["specialty"] if "specialty" in pred else "General Physician",
        "matched_count": len(pred["matched_symptoms"]),
        "total_indicators": len(pred["all_symptoms"]),
        "confidence": knn_result["confidence"],
    })


@app.route("/api/hospitals", methods=["POST"])
def get_hospitals():
    """
    Runs A* and GBFS internally to find and rank hospitals by distance.
    Returns only hospital info cards — no algorithm details shown to user.
    """
    data = request.get_json()
    patient_pos = data.get("patient_pos", [5, 0]) if data else [5, 0]

    # ── Internal algorithm call ──────────────────────────────────────────
    result = find_hospitals(patient_pos)
    # ────────────────────────────────────────────────────────────────────

    # Build clean hospital cards sorted by proximity (A* determined order internally)
    hospitals_clean = []
    for h in result["hospitals"]:
        path_len = h["astar"].get("path_length", 999)
        if path_len == 999:
            continue
        hospitals_clean.append({
            "name":      h["name"],
            "address":   h.get("address", ""),
            "phone":     h.get("phone", ""),
            "emergency": h.get("emergency", False),
            "distance":  f"{path_len * 100}m away",   # convert grid steps to readable distance
            "nearest":   h["name"] == result["nearest"]["name"],
        })

    # Merge static hospital info (address/phone) from dataset
    hosp_map = {h["name"]: h for h in HOSPITALS}
    for hc in hospitals_clean:
        info = hosp_map.get(hc["name"], {})
        hc["address"] = info.get("address", hc["address"])
        hc["phone"]   = info.get("phone",   hc["phone"])
        hc["emergency"] = info.get("emergency", False)

    return jsonify({"status": "success", "hospitals": hospitals_clean})


@app.route("/api/doctors", methods=["POST"])
def get_doctors():
    """
    Uses the predicted specialty (derived from KNN internally) to
    filter and return matching doctors. No algorithm names in response.
    """
    data = request.get_json()
    specialty = data.get("specialty", "General Physician") if data else "General Physician"

    matched = [d for d in DOCTORS if d["specialty"] == specialty]
    # Also add general physicians as fallback
    general = [d for d in DOCTORS if d["specialty"] == "General Physician" and specialty != "General Physician"]

    return jsonify({
        "status": "success",
        "specialty": specialty,
        "doctors": matched,
        "also_available": general[:1],
    })


if __name__ == "__main__":
    print("\n" + "="*50)
    print("  Cure Me — Starting Server")
    print("  Open: http://127.0.0.1:5000")
    print("="*50 + "\n")
    app.run(debug=True, port=5000)
