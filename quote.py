import csv

def load_pricing(csv_path):
    pricing_data = {}
    with open(csv_path, newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        for row in reader:
            material = row["material"].strip().lower()
            price = float(row["price_per_sq_inch"])
            pricing_data[material] = price
    return pricing_data

def calculate_quote(material, length, width, quantity, finish, project_type, complexity, pricing_data):
    material = material.strip().lower()
    area = length * width
    base_material_cost = pricing_data.get(material, 0) * area * quantity

    # Finish cost
    finish_rates = {"none": 0, "polished": 0.10, "powder-coated": 0.15}
    finish_cost = base_material_cost * finish_rates.get(finish, 0)

    # Labor estimation
    labor_rates = {"cutting": 30, "bending": 40, "engraving": 50, "welding": 60}
    estimated_hours = area * 0.01  # Example: 0.01 hours per sq inch
    labor_cost = estimated_hours * labor_rates.get(project_type, 30)

    # Complexity markup
    complexity_multipliers = {"basic": 1.0, "moderate": 1.2, "intricate": 1.5}
    complexity_markup = (base_material_cost + labor_cost) * (complexity_multipliers.get(complexity, 1.0) - 1)

    # Tooling fee
    tooling_fees = {"cutting": 10, "bending": 15, "engraving": 20, "welding": 25}
    tooling_fee = tooling_fees.get(project_type, 10)

    total = base_material_cost + finish_cost + labor_cost + complexity_markup + tooling_fee
    return round(total, 2)
