"""Assignment 2: Ecosystem Analysis - Food Chain and Energy Flow
Run: python assignment2_ecosystem_energy_flow.py
"""
def ecosystem_flow(name, producer_energy):
    levels = ["Producers", "Primary consumers", "Secondary consumers", "Tertiary consumers"]
    energies = [producer_energy]
    for _ in range(3):
        energies.append(energies[-1] * 0.10)
    losses = [energies[i] - energies[i + 1] for i in range(3)] + [energies[3]]
    print(f"\n{name.upper()} ECOSYSTEM")
    print(f"{'Trophic level':<24}{'Energy available':>18}{'Energy lost':>16}")
    for level, energy, loss in zip(levels, energies, losses):
        print(f"{level:<24}{energy:>18.2f}{loss:>16.2f}")
    return energies

def main():
    print("ECOSYSTEM ENERGY FLOW (10% TRANSFER RULE)")
    results = {}
    for ecosystem in ["Forest", "Grassland"]:
        while True:
            try:
                energy = float(input(f"Enter initial producer energy for {ecosystem} (kJ): "))
                if energy < 0:
                    print("Enter a non-negative value.")
                    continue
                results[ecosystem] = ecosystem_flow(ecosystem, energy)
                break
            except ValueError:
                print("Enter a valid number.")

    print("\nCOMPARISON")
    for ecosystem, values in results.items():
        print(f"{ecosystem}: {values[0]:.2f} kJ at producers -> {values[-1]:.2f} kJ at tertiary consumers")
    try:
        import matplotlib.pyplot as plt
        for ecosystem, values in results.items():
            plt.plot(["Producers", "Primary", "Secondary", "Tertiary"], values,
                     marker="o", label=ecosystem)
        plt.title("Energy Available at Each Trophic Level")
        plt.xlabel("Trophic level")
        plt.ylabel("Energy (kJ)")
        plt.legend()
        plt.tight_layout()
        plt.savefig("assignment2_energy_flow.png")
        plt.show()
    except ImportError:
        print("Install matplotlib to display/save the graph: pip install matplotlib")

if __name__ == "__main__":
    main()
