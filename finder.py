# 1. Creating a database of medicinal plants and their active compounds
plant_database = {
    "neem": {
        "scientific_name": "Azadirachta indica",
        "active_compounds": ["Azadirachtin", "Nimbidin", "Gedunin"],
        "plant_part": "Leaves and Seeds",
        "therapeutic_use": "Antiseptic, anti-inflammatory, and antimicrobial.",
    },
    "tulsi": {
        "scientific_name": "Ocimum sanctum",
        "active_compounds": ["Eugenol", "Caryophyllene", "Ursolic acid"],
        "plant_part": "Leaves",
        "therapeutic_use": "Immunomodulator, antistress, and antioxidant.",
    },
    "ashwagandha": {
        "scientific_name": "Withania somnifera",
        "active_compounds": ["Withanolides", "Withaferin A", "Somniferine"],
        "plant_part": "Roots",
        "therapeutic_use": "Adaptogen, stress relief, and nervous system support.",
    },
    "turmeric": {
        "scientific_name": "Curcuma longa",
        "active_compounds": ["Curcumin", "Demethoxycurcumin", "Turmerone"],
        "plant_part": "Rhizome",
        "therapeutic_use": "Potent antioxidant and anti-inflammatory agent.",
    },
}


# 2. Function to search for a plant
def find_phytochemicals(plant_name):
    # Convert input to lowercase to prevent typing/case errors
    query = plant_name.strip().lower()

    if query in plant_database:
        plant_info = plant_database[query]
        print(f"🌿 --- Phytochemical Profile for {plant_name.capitalize()} ---")
        print(f"🔬 Scientific Name : {plant_info['scientific_name']}")
        print(f"🌱 Used Part      : {plant_info['plant_part']}")
        print(
            f"🧪 Active Compounds: {', '.join(plant_info['active_compounds'])}"
        )
        print(f"💊 Medical Use     : {plant_info['therapeutic_use']}")
        print("-" * 40)
    else:
        print(
            f"❌ '{plant_name}' not found in the database. Try: Neem, Tulsi, Ashwagandha, or Turmeric."
        )


# 3. Test the search tool!
find_phytochemicals("Tulsi")
