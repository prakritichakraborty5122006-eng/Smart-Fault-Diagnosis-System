from diagnosis import diagnose
from solutions import solutions

print("=== Smart Fault Diagnosis System ===")

temperature = float(input("Enter Temperature: "))
vibration = float(input("Enter Vibration: "))
pressure = float(input("Enter Pressure: "))

fault = diagnose(temperature, vibration, pressure)

print("\nDiagnosis:", fault)
print("Solution:", solutions[fault])

with open("history.txt", "a") as file:
    file.write(
        f"Temp={temperature}, Vib={vibration}, "
        f"Pressure={pressure}, Fault={fault}\n"
    )

print("\nRecord saved successfully.")