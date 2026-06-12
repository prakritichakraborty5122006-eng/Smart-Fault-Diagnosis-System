# Smart Fault Diagnosis System

## Project Overview

The Smart Fault Diagnosis System is a beginner-friendly Python project that helps diagnose faults in industrial machines using sensor data.

The program accepts:

* Temperature
* Vibration
* Pressure

Based on predefined rules, it identifies possible machine faults and suggests corrective actions.

---

## Features

* Accepts sensor readings from the user
* Detects machine faults
* Suggests solutions
* Saves diagnosis history to a file
* Simple and easy-to-understand Python code

---

## Project Structure

smart_fault_diagnosis/

├── main.py

├── diagnosis.py

├── solutions.py

├── history.txt

└── README.md

---

## Fault Detection Rules

| Condition        | Fault          |
| ---------------- | -------------- |
| Temperature > 90 | Overheating    |
| Vibration > 1.5  | High Vibration |
| Pressure < 80    | Low Pressure   |
| Otherwise        | Normal         |

---

## How to Run

1. Install Python on your computer.
2. Download or clone the project.
3. Open the project folder.
4. Run:

python main.py

5. Enter the sensor values when prompted.

---

## Example

Input:

Temperature: 95

Vibration: 0.8

Pressure: 100

Output:

Diagnosis: Overheating

Solution: Check cooling system and reduce load.

---

## Future Improvements

* Menu-based interface
* View diagnosis history
* CSV data storage
* Machine Learning prediction
* Flask web application
* AI chatbot integration

---

