from bio_metrics import Biomarker

bioinfo_database = []
num_biomarkers = int(input("How many biomarkers would you like to enter?: "))

for i in range(num_biomarkers):
  name = input("Enter the name of the biomarker: ")
  value = float(input("Enter its value: "))
  unit = input("Enter its measuring unit")
  biomarker_info = Biomarker(name, value, unit)
  bioinfo_database.append(biomarker_info)

for biomarker in bioinfo_database:
  print(biomarker)