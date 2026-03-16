class VitalSensor:
  hospital_ward = "Intensive Care Unit"

  def __init__(self, patient_id, biomarker, value, measuring_unit):
    self.id = patient_id
    self.marker = biomarker
    self.reading = value
    self.unit = measuring_unit

active_sensors = []

sensor_num = int(input("How many sensors to register?: "))

for i in range(sensor_num):
  get_patient_id = int(input("Patient ID: "))
  get_biomarker = input("Biomarker: ")
  get_value = int(input("Reading/Value: "))
  get_unit = input("Unit: ")

  patient_profile = VitalSensor(get_patient_id, get_biomarker, get_value, get_unit)

  active_sensors.append(patient_profile)

for sensor in active_sensors:
  print(f"Patient {sensor.id}'s {sensor.marker} is {sensor.reading}{sensor.unit}. in the {VitalSensor.hospital_ward}")