class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.curr_age = age
        self.height = height

    def grow(self) -> None:
        self.height += 1

    def age(self) -> None:
        self.curr_age += 1

    def get_info(self) -> str:
        return f"{self.name}: {self.height}cm, {self.curr_age} days old"


if __name__ == "__main__":
    rose = Plant("Rose", 25, 30)
    sun = Plant("Sunflower", 20, 30)
    start = rose.height
    for i in range(1, 8):
        print(f"=== Days {i} ===")
        print(rose.get_info())
        print(sun.get_info())
        end = rose.height
        rose.grow()
        rose.age()
        sun.grow()
        sun.age()
    print(f"Growth this week: +{end - start}cm")
