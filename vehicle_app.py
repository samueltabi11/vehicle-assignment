# vehicle_app.py

class Vehicle:
    """Superclass holding a vehicle type (e.g. car, truck, plane)."""
    def __init__(self, vehicle_type="unknown"):
        self.vehicle_type = vehicle_type

    def __str__(self):
        return f"Vehicle type: {self.vehicle_type}"


class Automobile(Vehicle):
    """Automobile inherits from Vehicle and adds car-specific fields."""
    def __init__(self, year, mark, model, doors, roof, vehicle_type="car"):
        super().__init__(vehicle_type)
        self.year = year
        self.mark = mark
        self.model = model
        self.doors = doors
        self.roof = roof

    def __str__(self):
        lines = [
            f"Vehicle type: {self.vehicle_type}",
            f"Year: {self.year}",
            f"Mark: {self.mark}",
            f"Model: {self.model}",
            f"Number of doors: {self.doors}",
            f"Type of roof: {self.roof}"
        ]
        return "\n".join(lines)


def _parse_doors(s: str):
    s = s.strip().lower()
    if s.isdigit():
        val = int(s)
    elif s in ("two", "two-door", "two doors"):
        val = 2
    elif s in ("four", "four-door", "four doors"):
        val = 4
    else:
        raise ValueError("Doors must be 2 or 4")
    if val not in (2, 4):
        raise ValueError("Doors must be 2 or 4")
    return val


def _parse_roof(s: str):
    s = s.strip().lower()
    if s in ("solid", "solid roof", "solid-roof"):
        return "solid"
    if s in ("sun", "sunroof", "sun roof", "sun-roof"):
        return "sun roof"
    raise ValueError("Roof must be 'solid' or 'sun roof' (or equivalents)")


def prompt_for_automobile():
    print("Enter automobile information (press Enter after each):\n")
    vehicle_type = "car"

    while True:
        year_input = input("Year (e.g., 2022): ").strip()
        if year_input.isdigit() and 1886 <= int(year_input) <= 2100:
            year = int(year_input)
            break
        print("Please enter a valid year (numeric, e.g., 2022).")

    while True:
        mark = input("Mark (e.g., Toyota): ").strip()
        if mark:
            break
        print("Mark cannot be empty.")

    while True:
        model = input("Model (e.g., Corolla): ").strip()
        if model:
            break
        print("Model cannot be empty.")

    while True:
        doors_input = input("Number of doors (2 or 4): ").strip()
        try:
            doors = _parse_doors(doors_input)
            break
        except ValueError:
            print("Invalid input. Please enter 2 or 4 (or 'two'/'four').")

    while True:
        roof_input = input("Type of roof (solid or sun roof): ").strip()
        try:
            roof = _parse_roof(roof_input)
            break
        except ValueError:
            print("Invalid input. Use 'solid' or 'sun roof' (or 'sunroof').")

    return Automobile(year=year, mark=mark, model=model, doors=doors, roof=roof, vehicle_type=vehicle_type)


def main():
    print("=== Automobile data entry ===")
    car = prompt_for_automobile()
    print("\nYou entered:\n")
    print(car)


if __name__ == "__main__":
    main()
