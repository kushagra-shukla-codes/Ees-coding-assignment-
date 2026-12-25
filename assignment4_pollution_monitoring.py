"""Assignment 4: Environmental Pollution Monitoring and Analysis
Run: python assignment4_pollution_monitoring.py
AQI bands used: 0-50 Good, 51-100 Satisfactory, 101-200 Moderate,
201-300 Poor, 301-400 Very Poor, 401+ Severe.
"""
def aqi_category(aqi):
    if aqi <= 50: return "Good"
    if aqi <= 100: return "Satisfactory"
    if aqi <= 200: return "Moderate"
    if aqi <= 300: return "Poor"
    if aqi <= 400: return "Very Poor"
    return "Severe"

def get_float(prompt, minimum=None):
    while True:
        try:
            value = float(input(prompt))
            if minimum is not None and value < minimum:
                print(f"Value must be at least {minimum}.")
                continue
            return value
        except ValueError:
            print("Enter a valid number.")

def main():
    print("ENVIRONMENTAL POLLUTION MONITORING")
    aqi = get_float("Air Quality Index (AQI): ", 0)
    ph = get_float("Water pH: ", 0)
    turbidity = get_float("Water turbidity (NTU): ", 0)
    dissolved_oxygen = get_float("Dissolved oxygen (mg/L): ", 0)
    noise = get_float("Recorded noise level (dB): ", 0)
    noise_limit = get_float("Permissible noise limit for this assessment (dB): ", 0)

    ph_ok = 6.5 <= ph <= 8.5
    noise_ok = noise <= noise_limit
    # For a simple relative comparison, use the stated assessment reference values.
    # Turbidity reference is 5 NTU; dissolved oxygen reference is 5 mg/L minimum.
    checks = {
        "AQI": (aqi, 100, "lower is better"),
        "Turbidity": (turbidity, 5, "lower is better"),
        "Noise": (noise, noise_limit if noise_limit > 0 else 1, "lower is better")
    }
    severity = {name: value / limit for name, (value, limit, _) in checks.items()}
    highest = max(severity, key=severity.get)

    print("\nPOLLUTION ANALYSIS")
    print(f"AQI category: {aqi_category(aqi)}")
    print(f"Water pH: {ph:.2f} - {'Within' if ph_ok else 'Outside'} the specified normal range (6.5-8.5)")
    print(f"Turbidity: {turbidity:.2f} NTU (simple reference: <= 5 NTU)")
    print(f"Dissolved oxygen: {dissolved_oxygen:.2f} mg/L (simple reference: >= 5 mg/L)")
    print(f"Noise: {noise:.2f} dB - {'Within' if noise_ok else 'Above'} user-entered limit")
    print(f"Highest relative indicator among AQI, turbidity and noise: {highest}")
    print("\nSUGGESTED CONTROL MEASURES")
    print("- Reduce vehicle and industrial emissions; increase green cover.")
    print("- Treat wastewater and prevent untreated discharge.")
    print("- Control dust and monitor water quality regularly.")
    print("- Use silencers, barriers and time limits to reduce noise.")

    try:
        import matplotlib.pyplot as plt
        labels = ["AQI", "Turbidity (NTU)", "Noise (dB)"]
        vals = [aqi, turbidity, noise]
        plt.bar(labels, vals)
        plt.title("Recorded Pollution Indicators (raw values; different units)")
        plt.ylabel("Recorded value")
        plt.tight_layout()
        plt.savefig("assignment4_pollution_comparison.png")
        plt.show()
    except ImportError:
        print("Install matplotlib to display/save the graph: pip install matplotlib")

if __name__ == "__main__":
    main()
