class SecurePlant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.__age = 0
        self.__heigth = 0
        print(f"Plant created: {name}")
        self.set_heigth(height)
        self.set_age(age)

    def set_heigth(self, height: float) -> None:
        if height < 0:
            print(
                f"Invalid operation attempted: height {height}cm [REJECTED]",
                "Security: Negative height rejected",
                sep="\n"
            )
        else:
            print(f"Height updated: {height}cm [OK]")
            self.__heigth = height

    def set_age(self, age: int) -> None:
        if age < 0:
            print(
                f"Invalid operation attempted: age {age} days [REJECTED]",
                "Security: Negative age rejected",
                sep="\n"
            )
        else:
            print(f"Age updated: {age} days [OK]")
            self.__age = age

    def get_height(self) -> float:
        return self.__heigth

    def get_age(self) -> int:
        return self.__age


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = SecurePlant("Rose", 25, 30)
    print()
    rose.set_heigth(-5)
    print()
    print(f"Current plant: {rose.name} ({rose.get_height()}cm, "
          f"{rose.get_age()} days)")
