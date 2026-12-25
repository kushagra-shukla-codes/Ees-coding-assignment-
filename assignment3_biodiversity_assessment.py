"""Assignment 3: Biodiversity Assessment and Conservation Analysis
Run: python assignment3_biodiversity_assessment.py
"""
def main():
    records = []
    print("BIODIVERSITY DATA ENTRY")
    print("Enter at least one species. Categories: common, endangered, endemic.")
    while True:
        name = input("Species name (or press Enter to finish): ").strip()
        if not name:
            if records:
                break
            print("Please enter at least one species.")
            continue
        category = input("Category (common/endangered/endemic): ").strip().lower()
        while category not in {"common", "endangered", "endemic"}:
            category = input("Invalid category. Enter common, endangered or endemic: ").strip().lower()
        while True:
            try:
                count = int(input("Number of individuals: "))
                if count < 0:
                    print("Count cannot be negative.")
                    continue
                break
            except ValueError:
                print("Enter a whole number.")
        records.append({"name": name, "category": category, "count": count})

    total_population = sum(r["count"] for r in records)
    endangered_count = sum(1 for r in records if r["category"] == "endangered")
    lowest = min(records, key=lambda r: r["count"])
    endangered_pct = endangered_count / len(records) * 100

    print("\nBIODIVERSITY SUMMARY")
    print(f"{'Species':<22}{'Category':<16}{'Individuals':>13}")
    for r in records:
        print(f"{r['name']:<22}{r['category']:<16}{r['count']:>13}")
    print(f"\nTotal species: {len(records)}")
    print(f"Total population: {total_population}")
    print(f"Species with lowest population: {lowest['name']} ({lowest['count']} individuals)")
    print(f"Endangered species: {endangered_count} ({endangered_pct:.2f}% of recorded species)")

    print("\nSUGGESTED CONSERVATION MEASURES")
    print("- Protect and restore natural habitats.")
    print("- Prevent hunting, poaching and illegal wildlife trade.")
    print("- Monitor populations and reduce pollution.")
    print("- Support awareness and community conservation programmes.")

if __name__ == "__main__":
    main()
