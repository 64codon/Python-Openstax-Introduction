# Get the wavelength
wavelength_in_nm = int(input("Enter a wavelength in nanometres: "))

# Make a colour list:
colours = ["violet", "blue", "cyan", "green", "yellow", "orange", "red"]

# Determine the visible light colour
if (wavelength_in_nm ) < 449:
  print("The wavelength is out of the visible light range.")

elif (wavelength_in_nm <= 449):
  print(f"The wavelength {wavelength_in_nm}nm. represents the colour: {colours[0]}.")

elif (wavelength_in_nm <= 484):
  print(f"The wavelength {wavelength_in_nm}nm. represents the colour: {colours[1]}.")

elif (wavelength_in_nm <= 499):
  print(f"The wavelength {wavelength_in_nm}nm. represents the colour: {colours[2]}.")

elif (wavelength_in_nm <= 564):
  print(f"The wavelength {wavelength_in_nm}nm. represents the colour: {colours[3]}.")

elif (wavelength_in_nm <= 589):
  print(f"The wavelength {wavelength_in_nm}nm. represents the colour: {colours[4]}.")

elif (wavelength_in_nm <= 624):
  print(f"The wavelength {wavelength_in_nm}nm. represents the colour: {colours[5]}.")

elif (wavelength_in_nm <= 750):
  print(f"The wavelength {wavelength_in_nm}nm. represents the colour: {colours[6]}.")

else:
  print("The wavelength is out of the visible light range.")