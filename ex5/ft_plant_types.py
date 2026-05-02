class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.age = age
        self.height = height


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color

    def bloom(self) -> None:
        print(f"{self.name} is blooming beautifully!\n")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self) -> None:
        value = self.trunk_diameter * 1.56
        print(f"{self.name} provides {value:.0f} square meters of shade\n")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int, harvest_season: str,
                 nutritional_value: str) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value


if __name__ == "__main__":
    PlantsFlower = [
        Flower("Rose", 25, 30, "red"),
        Flower("Cactus", 5, 90, "green")
    ]
    PlantsTree = [
        Tree("Oak", 500, 1825, 50),
        Tree("orange", 300, 850, 30)
    ]
    PlantsVegitables = [
        Vegetable("Tomato", 80, 90, "summer", "C"),
        Vegetable("potatoes", 200, 365, "summer", "C"),
    ]
    list_all = [PlantsFlower, PlantsTree, PlantsVegitables]
    print("=== Garden Plant Types ===")
    for first, last in list_all:
        if first:
            print(f"{first.name} ({first.__class__.__name__}):"
                  f"{first.height}cm, {first.age} days", end="\0")
            if first.__class__.__name__ == "Flower":
                print(f", {first.color} color")
                first.bloom()
            if first.__class__.__name__ == "Tree":
                print(f", {first.trunk_diameter}cm diameter")
                first.produce_shade()
            if first.__class__.__name__ == "Vegetable":
                print(f", {first.harvest_season} harvest")
                print(f"{first.name} is rich in vitamin"
                      f" {first.nutritional_value}")
        if not last:
            print(f"{last.name} ({last.__class__.__name__}):"
                  f"{last.height}cm, {last.age} days", end="\0")
            if last.__class__.__name__ == "Flower":
                print(f", {last.color} color")
                last.bloom()
            if last.__class__.__name__ == "Tree":
                print(f", {last.trunk_diameter}cm diameter")
                last.produce_shade()
            if last.__class__.__name__ == "Vegetable":
                print(f", {last.harvest_season} harvest")
                print(f"{last.name} is rich in vitamin"
                      f" {last.nutritional_value}")
