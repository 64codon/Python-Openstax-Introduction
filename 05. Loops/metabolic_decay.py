# Get the drug's initial concentration
drug_conc = int(input("Enter Drug Concentration: "))
print(f"The drug's initial concentration is: {drug_conc}")
print()

# Store the initial onboard concentration
drug_onboard = drug_conc

# Get the drug's decay rate
drug_decay = int(input("Enter the Drug's Decay Rate: "))

# Ensure that the drug decay rate is a positive value
if drug_decay < 0:
  print("Error: The drug decay rate must be a positive value.")
  quit()

# Initialize the drug's accumulated critical concentrations over time
total_critical = 0

# While statement
while drug_onboard > 0: # Every step represents one hour until the drug vanishes
  if drug_onboard % 2 == 0: # The critical concentration condition
    total_critical += drug_onboard
  drug_onboard -= drug_decay

# Print the total sum of critical concentrations
print()
print(f"The sum of critical concentrations is: {total_critical}")
