lab_results = [
    {"patient_id": "T1D-042", "biomarker": "HbA1c", "value": 6.8},
    {"patient_id": "IBD-108", "biomarker": "Calprotectin", "value": 150},
    {"patient_id": "T1D-042", "biomarker": "Fasting_Glucose", "value": 112},
    {"patient_id": "IBD-108", "biomarker": "CRP", "value": 8.5},
    {"patient_id": "CTRL-001", "biomarker": "Fasting_Glucose", "value": 95}
]

# The empty database you need to populate
patient_database = {}

# Iterate over the lab_results dictionary
for patient_data in lab_results:
  
  if patient_data["patient_id"] not in patient_database:
    patient_database[patient_data["patient_id"]] = {}

  patient_database[patient_data["patient_id"]][patient_data["biomarker"]] = patient_data["value"]

# Print the newly patient_database populated dictionary
print(patient_database)