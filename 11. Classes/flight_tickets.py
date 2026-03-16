class FlightTicket:
  airline = "Oceanic Airlines"
  airline_code = "OA"

  def __init__(self):
    self.flight_num = 1
    self.airport = "JFK"
    self.gate = "T1 - 1"
    self.time = "8:00"
    self.seat = "1A"
    self.passenger = "unknown"


  def print_info(self):
    print('Passenger', self.passenger, 'departs on flight #', self.flight_num, 
          'at', self.time, 'from', self.airport, self.gate, 'in seat', self.seat)
      
ticket_1 = FlightTicket()
ticket_1.flight_num = int(input("Enter the Flight Number: "))
ticket_1.airport = input("Enter Airport Name: ")
ticket_1.gate = input("Enter the Gate: ")
ticket_1.time = input("Enter the Time: ")
ticket_1.seat = input("Enter the Seat Number: ")
ticket_1.passenger = input("Enter the passenger's name: ")

ticket_1.print_info()