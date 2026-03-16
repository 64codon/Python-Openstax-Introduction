coils = [
    ("Alpha", 100, 2.5, 15.0),
    ("Beta-Max", 250, 1.25, 5.0),
    ("Gamma", 50, 10.0, 125.0)
]

header_row = [
  "Coil Name",
  "Turns",
  "Current (A)",
  "Torque (N.m)"
]

template_header = "|  {0:<15}  |  {1:^7}  |  {2:^15}  |  {3:>15}  |"
template_body = "|  {0:<15}  |  {1:^7d}  |  {2:^+15.3f}  |  {3:>015.2f}  |"

print(template_header.format(header_row[0], header_row[1], header_row[2], header_row[3]))

for variable in coils:
  print(template_body.format(variable[0], variable[1], variable[2], variable[3]))