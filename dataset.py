# ─── DATASET ─────────────────────────────────────────────────────────────────

SYMPTOMS = [
    "fever", "cough", "fatigue", "headache", "body_ache", "sore_throat",
    "chills", "sweating", "nausea", "thirst", "frequent_urination",
    "blurred_vision", "weight_loss", "shortness_of_breath", "chest_pain",
    "rash", "joint_pain", "diarrhea", "abdominal_pain", "runny_nose",
    "sneezing", "sensitivity_to_light", "dizziness", "pale_skin",
    "vomiting", "bloating", "weakness"
]

SYMPTOM_LABELS = {
    "fever": "Fever", "cough": "Cough", "fatigue": "Fatigue",
    "headache": "Headache", "body_ache": "Body Ache", "sore_throat": "Sore Throat",
    "chills": "Chills", "sweating": "Sweating", "nausea": "Nausea",
    "thirst": "Excessive Thirst", "frequent_urination": "Frequent Urination",
    "blurred_vision": "Blurred Vision", "weight_loss": "Weight Loss",
    "shortness_of_breath": "Shortness of Breath", "chest_pain": "Chest Pain",
    "rash": "Skin Rash", "joint_pain": "Joint Pain", "diarrhea": "Diarrhea",
    "abdominal_pain": "Abdominal Pain", "runny_nose": "Runny Nose",
    "sneezing": "Sneezing", "sensitivity_to_light": "Light Sensitivity",
    "dizziness": "Dizziness", "pale_skin": "Pale Skin",
    "vomiting": "Vomiting", "bloating": "Bloating", "weakness": "Weakness"
}

DISEASES = [
    {
        "name": "Influenza (Flu)", "severity": "Moderate", "color": "#f59e0b",
        "specialty": "General Physician",
        "symptoms": ["fever","cough","fatigue","headache","body_ache","sore_throat","chills"],
        "description": "A viral respiratory infection affecting the nose, throat and lungs.",
        "advice": "Rest at home, stay hydrated, use OTC fever reducers. See a doctor if fever exceeds 39°C or symptoms worsen after 5 days."
    },
    {
        "name": "Malaria", "severity": "Severe", "color": "#ef4444",
        "specialty": "Infectious Disease Specialist",
        "symptoms": ["fever","chills","sweating","nausea","headache","fatigue","joint_pain","vomiting"],
        "description": "A mosquito-borne parasitic infection common in tropical regions including Pakistan.",
        "advice": "Seek immediate medical attention. Blood smear test required. Anti-malarial medication is necessary."
    },
    {
        "name": "Diabetes (Type 2)", "severity": "Chronic", "color": "#8b5cf6",
        "specialty": "Endocrinologist",
        "symptoms": ["thirst","frequent_urination","blurred_vision","weight_loss","fatigue","dizziness","weakness"],
        "description": "A metabolic disorder where the body fails to properly regulate blood sugar levels.",
        "advice": "Consult an endocrinologist immediately. Fasting blood glucose test required. Lifestyle changes and medication needed."
    },
    {
        "name": "Pneumonia", "severity": "Severe", "color": "#ef4444",
        "specialty": "Pulmonologist",
        "symptoms": ["fever","cough","shortness_of_breath","chest_pain","fatigue","chills","sweating"],
        "description": "A lung infection causing inflammation and fluid in the air sacs.",
        "advice": "Immediate medical care required. Chest X-ray and antibiotics needed. May require hospitalization."
    },
    {
        "name": "Dengue Fever", "severity": "Severe", "color": "#ef4444",
        "specialty": "Infectious Disease Specialist",
        "symptoms": ["fever","headache","rash","joint_pain","nausea","fatigue","body_ache","vomiting"],
        "description": "A mosquito-borne viral disease causing high fever and severe pain.",
        "advice": "Hospitalization may be required. Monitor platelet count closely. Stay well hydrated."
    },
    {
        "name": "Typhoid", "severity": "Moderate", "color": "#f59e0b",
        "specialty": "Gastroenterologist",
        "symptoms": ["fever","abdominal_pain","nausea","headache","fatigue","diarrhea","vomiting","weakness"],
        "description": "A bacterial infection spread via contaminated food or water, common in South Asia.",
        "advice": "Antibiotics required. Strict hygiene and clean water essential. Rest and oral rehydration therapy."
    },
    {
        "name": "Common Cold", "severity": "Mild", "color": "#22c55e",
        "specialty": "General Physician",
        "symptoms": ["cough","sore_throat","runny_nose","sneezing","fatigue","headache"],
        "description": "A mild viral upper respiratory tract infection, usually harmless.",
        "advice": "Rest, warm fluids, OTC decongestants. Resolves in 7–10 days. No antibiotics needed."
    },
    {
        "name": "Migraine", "severity": "Moderate", "color": "#f59e0b",
        "specialty": "Neurologist",
        "symptoms": ["headache","nausea","sensitivity_to_light","blurred_vision","dizziness","vomiting"],
        "description": "Recurring intense headaches often accompanied by sensory disturbances.",
        "advice": "Rest in a dark quiet room. OTC pain relievers can help. Consult a neurologist for chronic migraines."
    },
    {
        "name": "Anemia", "severity": "Moderate", "color": "#f59e0b",
        "specialty": "Hematologist",
        "symptoms": ["fatigue","dizziness","shortness_of_breath","pale_skin","weakness","headache"],
        "description": "Deficiency in red blood cells reducing oxygen delivery to organs and tissues.",
        "advice": "Complete blood count test required. Iron supplements or dietary iron increase. Consult a hematologist."
    },
    {
        "name": "Gastritis", "severity": "Mild", "color": "#22c55e",
        "specialty": "Gastroenterologist",
        "symptoms": ["abdominal_pain","nausea","vomiting","bloating","fatigue","diarrhea"],
        "description": "Inflammation of the stomach lining, often from H. pylori or NSAIDs.",
        "advice": "Antacids, avoid spicy food and alcohol. If persistent, H. pylori test recommended."
    },
]

SYMPTOM_GROUPS = {
    "Respiratory": ["fever","cough","sore_throat","shortness_of_breath","runny_nose","sneezing","chest_pain"],
    "Neurological": ["headache","dizziness","blurred_vision","sensitivity_to_light"],
    "Systemic":    ["fatigue","body_ache","chills","sweating","weight_loss","pale_skin","weakness"],
    "Digestive":   ["nausea","vomiting","diarrhea","abdominal_pain","bloating"],
    "Circulatory": ["joint_pain","rash","thirst","frequent_urination"],
}

# Doctors database — matched by specialty
DOCTORS = [
    {"name":"Dr. Ahmed Raza",      "specialty":"General Physician",             "hospital":"City Medical Center", "experience":"12 years","rating":4.8,"available":"Mon–Sat","fee":"Rs. 1,500"},
    {"name":"Dr. Sara Malik",      "specialty":"General Physician",             "hospital":"Al-Shifa Clinic",     "experience":"8 years", "rating":4.6,"available":"Mon–Fri","fee":"Rs. 1,200"},
    {"name":"Dr. Usman Tariq",     "specialty":"Infectious Disease Specialist", "hospital":"General Hospital",    "experience":"15 years","rating":4.9,"available":"Mon–Thu","fee":"Rs. 2,500"},
    {"name":"Dr. Nadia Hussain",   "specialty":"Infectious Disease Specialist", "hospital":"Medical Center",      "experience":"10 years","rating":4.7,"available":"Tue–Sat","fee":"Rs. 2,000"},
    {"name":"Dr. Bilal Chaudhry",  "specialty":"Endocrinologist",               "hospital":"Clinic Plus",         "experience":"18 years","rating":4.9,"available":"Mon–Fri","fee":"Rs. 3,000"},
    {"name":"Dr. Amna Sheikh",     "specialty":"Endocrinologist",               "hospital":"City Medical Center", "experience":"11 years","rating":4.7,"available":"Wed–Sun","fee":"Rs. 2,800"},
    {"name":"Dr. Farhan Qureshi",  "specialty":"Pulmonologist",                 "hospital":"General Hospital",    "experience":"14 years","rating":4.8,"available":"Mon–Sat","fee":"Rs. 2,500"},
    {"name":"Dr. Zara Ahmed",      "specialty":"Pulmonologist",                 "hospital":"Medical Center",      "experience":"9 years", "rating":4.5,"available":"Mon–Fri","fee":"Rs. 2,000"},
    {"name":"Dr. Kamran Ali",      "specialty":"Gastroenterologist",            "hospital":"Al-Shifa Clinic",     "experience":"13 years","rating":4.8,"available":"Mon–Fri","fee":"Rs. 2,200"},
    {"name":"Dr. Hina Baig",       "specialty":"Gastroenterologist",            "hospital":"Clinic Plus",         "experience":"7 years", "rating":4.6,"available":"Tue–Sat","fee":"Rs. 1,800"},
    {"name":"Dr. Sohail Akhtar",   "specialty":"Neurologist",                   "hospital":"City Medical Center", "experience":"16 years","rating":4.9,"available":"Mon–Thu","fee":"Rs. 3,500"},
    {"name":"Dr. Faiza Nawaz",     "specialty":"Neurologist",                   "hospital":"General Hospital",    "experience":"10 years","rating":4.7,"available":"Mon–Sat","fee":"Rs. 3,000"},
    {"name":"Dr. Imran Saleem",    "specialty":"Hematologist",                  "hospital":"Medical Center",      "experience":"12 years","rating":4.8,"available":"Mon–Fri","fee":"Rs. 2,500"},
    {"name":"Dr. Sana Javed",      "specialty":"Hematologist",                  "hospital":"General Hospital",    "experience":"9 years", "rating":4.6,"available":"Tue–Sat","fee":"Rs. 2,200"},
]

GRID_SIZE = 10
HOSPITALS = [
    {"pos":[1,8],"name":"City Medical Center","address":"Block 5, Gulberg",       "phone":"051-111-2222","emergency":True},
    {"pos":[8,1],"name":"General Hospital",   "address":"Main Boulevard, F-8",    "phone":"051-111-3333","emergency":True},
    {"pos":[9,8],"name":"Medical Center",     "address":"Jinnah Ave, Blue Area",  "phone":"051-111-4444","emergency":False},
    {"pos":[4,4],"name":"Al-Shifa Clinic",   "address":"G-10 Markaz, Islamabad", "phone":"051-111-5555","emergency":False},
    {"pos":[0,3],"name":"Clinic Plus",        "address":"Sector I-8, Islamabad",  "phone":"051-111-6666","emergency":False},
]
OBSTACLES = [
    [2,3],[2,4],[2,5],[3,5],[4,5],[5,5],
    [5,4],[6,2],[6,3],[7,5],[7,6],[3,8],[4,8]
]
