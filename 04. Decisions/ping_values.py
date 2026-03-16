ping = int(input())

ping_report = "Low to Average" if ping < 150 else "Too high"

print()
print(ping_report)