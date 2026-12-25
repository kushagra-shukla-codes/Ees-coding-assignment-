"""Assignment 5: Rainwater Harvesting and Water Conservation Calculator
Run: python assignment5_rainwater_harvesting.py
"""
def get_float(prompt, minimum=0):
    while True:
        try:
            value = float(input(prompt))
            if value < minimum:
                print(f"Enter a value >= {minimum}.")
                continue
            return value
        except ValueError:
            print("Enter a valid number.")

def main():
    print("RAINWATER HARVESTING AND WATER DEMAND CALCULATOR")
    area = get_float("Rooftop area (m^2): ")
    rainfall = get_float("Annual rainfall (mm): ")
    efficiency = get_float("Collection efficiency (percent, 0-100): ")
    while efficiency > 100:
        print("Efficiency cannot exceed 100%.")
        efficiency = get_float("Collection efficiency (percent, 0-100): ")
    people = get_float("Number of people: ")
    daily_use = get_float("Daily water consumption per person (litres): ")

    c = efficiency / 100
    harvested = area * rainfall * c / 1000  # cubic metres
    annual_demand = people * daily_use * 365 / 1000  # cubic metres
    coverage = harvested / annual_demand * 100 if annual_demand else 0

    print("\nWATER CONSERVATION RESULTS")
    print(f"Potential rainwater harvested: {harvested:.2f} m^3/year")
    print(f"Annual water demand: {annual_demand:.2f} m^3/year")
    print(f"Demand potentially met: {coverage:.2f}%")
    if coverage >= 100:
        print("The estimated harvest equals or exceeds the annual demand.")
    else:
        print("The estimated harvest covers only part of the annual demand.")
    print("\nSUGGESTED MEASURES")
    print("- Install roof gutters, first-flush devices and suitable storage.")
    print("- Filter and maintain the collection system.")
    print("- Repair leaks and use water-efficient fixtures.")
    print("- Reuse suitable greywater and monitor consumption.")

if __name__ == "__main__":
    main()
