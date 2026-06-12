def diagnose(temperature, vibration, pressure):

    if temperature > 90:
        return "Overheating"

    elif vibration > 1.5:
        return "High Vibration"

    elif pressure < 80:
        return "Low Pressure"

    else:
        return "Normal"