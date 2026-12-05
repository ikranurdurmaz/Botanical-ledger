import json
import os
from datetime import datetime

DATA_FILE = "plants.json"


def load_plants():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        return json.load(file)


def save_plants(plants):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(plants, file, ensure_ascii=False, indent=4)


def add_plant():
    print("\n--- Add a New Plant ---")
    name = input("Plant Name (e.g., Sage): ").strip()
    latin_name = input("Latin Name (e.g., Salvia officinalis): ").strip()
    benefits = input("Benefits / Uses: ").strip()
    care_notes = input("Care and Drying Notes: ").strip()

    plants = load_plants()
    plants.append({
        "id": len(plants) + 1,
        "name": name,
        "latin_name": latin_name,
        "benefits": benefits,
        "care_notes": care_notes,
        "added_date": datetime.now().strftime("%Y-%m-%d")
    })
    save_plants(plants)
    print(f"\n[✓] '{name}' has been added to the catalog!")


def list_plants():
    plants = load_plants()
    if not plants:
        print("\n[!] No plants found in the catalog yet.")
        return

    print("\n=== Saved Plants ===")
    for plant in plants:
        print(f"\nID: {plant['id']} | {plant['name']} ({plant['latin_name']})")
        print(f"   • Benefits : {plant['benefits']}")
        print(f"   • Care     : {plant['care_notes']}")
        print(f"   • Date     : {plant['added_date']}")


def search_plant():
    query = input("\nSearch by plant name, Latin name, or benefit: ").strip().lower()
    plants = load_plants()
    results = [
        p for p in plants
        if query in p["name"].lower() or query in p["latin_name"].lower() or query in p["benefits"].lower()
    ]

    if not results:
        print("\n[!] No matching records found.")
        return

    print(f"\n=== Found {len(results)} result(s) for '{query}' ===")
    for p in results:
        print(f"- {p['name']} ({p['latin_name']}): {p['benefits']}")


def main():
    while True:
        print("\n==============================")
        print(" 🌿 BOTANICAL LEDGER CLI 🌿")
        print("==============================")
        print("1. Add a New Plant")
        print("2. List All Plants")
        print("3. Search Plants")
        print("4. Exit")

        choice = input("\nSelect an option (1-4): ").strip()

        if choice == "1":
            add_plant()
        elif choice == "2":
            list_plants()
        elif choice == "3":
            search_plant()
        elif choice == "4":
            print("Exiting...")
            break
        else:
            print("[!] Invalid choice, please enter a number between 1 and 4.")


if __name__ == "__main__":
    main()
