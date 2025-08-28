# Base class representing a Pharmacy
class Pharmacy:
    def __init__(self, name, location):
        self.name = name
        self.location = location
        self.inventory = {}  # Dictionary to store medication: stock

    def add_medication(self, med_name, quantity):
        if med_name in self.inventory:
            self.inventory[med_name] += quantity
        else:
            self.inventory[med_name] = quantity
        print(f"Added {quantity} of {med_name}. Current stock: {self.inventory[med_name]}")

    def update_stock(self, med_name, quantity):
        if med_name in self.inventory:
            self.inventory[med_name] = quantity
            print(f"Stock for {med_name} updated to {quantity}.")
        else:
            print(f"{med_name} not found in inventory.")

    def check_stock(self, med_name):
        return self.inventory.get(med_name, 0)

    def display_inventory(self):
        print(f"Inventory of {self.name} at {self.location}:")
        for med, qty in self.inventory.items():
            print(f"{med}: {qty}")

# Subclass to demonstrate encapsulation and polymorphism
class SpecializedPharmacy(Pharmacy):
    def __init__(self, name, location, specialty):
        super().__init__(name, location)
        self.specialty = specialty  # e.g., 'Pediatrics', 'Oncology'

    # Overriding display_inventory to include specialty info
    def display_inventory(self):
        print(f"Inventory of {self.name} ({self.specialty} Specialty) at {self.location}:")
        super().display_inventory()

    # Polymorphic behavior: methods shared but specialized
    def add_medication(self, med_name, quantity, prescription_required=False):
        if prescription_required:
            print(f"Note: {med_name} requires a prescription.")
        super().add_medication(med_name, quantity)

# Example usage
pharmacy1 = Pharmacy("HealthPlus Pharmacy", "Nairobi")
pharmacy1.add_medication("Paracetamol", 50)
pharmacy1.add_medication("Ibuprofen", 30)
pharmacy1.update_stock("Paracetamol", 60)
pharmacy1.display_inventory()

print()

special_pharmacy = SpecializedPharmacy("Care Health", "Mombasa", "Pediatrics")
special_pharmacy.add_medication("Amoxicillin", 20, prescription_required=True)
special_pharmacy.add_medication("Vitamin C", 40)
special_pharmacy.display_inventory()
