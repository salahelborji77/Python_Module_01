class Plant:
    counter: int = 0

    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age = age
        Plant.counter += 1
        print(f"Created: {name} ({height}cm, {age} days)")


if __name__ == "__main__":
    plants = [
        ("Rose", 25, 30),
        ("Oak", 200, 365),
        ("Cactus", 5, 90),
        ("Sunflower", 80, 45),
        ("Fern", 15, 120)
    ]
    print("=== Plant Factory Output ===")
    for name, height, age in plants:
        Plant(name, height, age)
    print(f"\nTotal plants created: {Plant.counter}")
