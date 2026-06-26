# 🏥 Disease Detector — AI Semester Project

> Smart Disease Detection using KNN, BFS, DFS, A*, and GBFS algorithms.

---

## 📁 Project Structure

```
disease-detector/
├── app.py                      ← Flask server (main entry point)
├── requirements.txt            ← Python dependencies
├── README.md
│
├── data/
│   ├── __init__.py
│   └── dataset.py              ← All diseases, symptoms, and map data
│
├── algorithms/
│   ├── __init__.py
│   ├── knn.py                  ← KNN classifier (ML)
│   ├── tree_search.py          ← BFS + DFS on symptom tree
│   └── pathfinding.py          ← A* + GBFS hospital finder
│
└── templates/
    └── index.html              ← Full HTML/CSS/JS frontend
```

---

## ⚙️ Setup & Run

### 1. Install Python dependencies
```bash
pip install -r requirements.txt
```

### 2. Run the Flask server
```bash
python app.py
```

### 3. Open in browser
```
http://127.0.0.1:5000
```

---

## 🧠 Algorithms Used

| Algorithm | File | Role |
|-----------|------|------|
| **KNN** | `algorithms/knn.py` | Classifies disease from symptom vector using Euclidean distance |
| **BFS** | `algorithms/tree_search.py` | Traverses symptom decision tree level by level |
| **DFS** | `algorithms/tree_search.py` | Traverses symptom decision tree depth-first |
| **A\*** | `algorithms/pathfinding.py` | Finds optimal shortest path to nearest hospital |
| **GBFS** | `algorithms/pathfinding.py` | Finds greedy approximate path to hospital |

---

## 🗂️ API Endpoints

| Method | Route | Description |
|--------|-------|-------------|
| GET  | `/` | Serve frontend |
| POST | `/api/diagnose` | Run all algorithms, return full results |
| GET  | `/api/symptoms` | Return symptom list and groups |
| GET  | `/api/diseases` | Return disease dataset |
| GET  | `/api/grid-info` | Return hospital map layout |

### Sample Request
```json
POST /api/diagnose
{
  "symptoms": ["fever", "chills", "nausea", "headache"],
  "patient_pos": [5, 0],
  "k": 3
}
```

---

## 📊 Dataset

- **10 diseases**: Flu, Malaria, Diabetes, Pneumonia, Dengue, Typhoid, Cold, Migraine, Anemia, Gastritis
- **27 symptoms** across 5 body systems
- **10×10 hospital grid** with obstacles and 4 hospitals

---

## 👨‍💻 Tech Stack

- **Backend**: Python 3, Flask
- **Frontend**: HTML5, CSS3, Vanilla JS
- **Algorithms**: Pure Python (no ML libraries needed)

---

*Semester Project · CS AI Module · Not for actual medical use*
