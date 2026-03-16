class Neuron():
  def fire(self):
    print("Signal sent.")

class MotorNeuron(Neuron):
  def fire(self):
    super().fire()
    print("Muscle fiber contracted")

neuron1 = MotorNeuron()
neuron1.fire()
