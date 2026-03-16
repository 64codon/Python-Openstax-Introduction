class LabInstrument():
  def __init__(self, instrument_name):
    self.name = instrument_name

  def turn_on(self):
    print(f"{self.name} is turned on")

class Centrifuge(LabInstrument):
  def spin(self, rpm):
    print(f"{self.name} has an RPM of {rpm}")


lab_instrument = Centrifuge("SIGMA 2-7")
lab_instrument.turn_on()
lab_instrument.spin(2000)