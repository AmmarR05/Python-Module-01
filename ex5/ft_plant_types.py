
class Plant:
    def __init__(self, name, height, days_old):
        self.name = name
        self.__height = 0
        self._days_old = 0
        self.set_height(height)
        self.set_age(days_old)

    def set_height(self, height):
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self.__height = height

    def get_height(self):
        return self.__height

    def set_age(self, age):
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._days_old = age

    def get_age(self):
        return self._days_old

    def show(self):
        print(
            f"{self.name}: {round(self.__height, 1)}cm, "
            f"{self._days_old} days old"
        )

    def grow(self):
        self.__height += 0.8

    def age(self):
        self._days_old += 1


class Flower(Plant):
    def __init__(self, name, height, days_old, color):
        super().__init__(name, height, days_old)
        self.color = color

    def bloom(self):
        print(f"{self.name} is blooming beautifully!")

    def show(self):
        super().show()
        print(f"Color: {self.color}")


class Tree(Plant):
    def __init__(self, name, height, days_old, trunk_diameter):
        super().__init__(name, height, days_old)
        self.trunk_diameter = trunk_diameter

    def produce_shade(self):
        print(
            f"Tree {self.name} now produces a shade of "
            f"{round(self.get_height(), 1)}cm long and "
            f"{round(self.trunk_diameter, 1)}cm wide."
        )

    def show(self):
        super().show()
        print(
            f"Trunk diameter: {round(self.trunk_diameter, 1)}cm"
        )


class Vegetable(Plant):
    def __init__(
        self, name, height, days_old,
        harvest_season, nutritional_value
    ):
        super().__init__(name, height, days_old)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def grow(self):
        self.set_height(self.get_height() + 2.1)
        self.nutritional_value += 1

    def show(self):
        super().show()
        print(f"Harvest season: {self.harvest_season}")
        print(
            f"Nutritional value: {self.nutritional_value}"
        )


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("=== Flower ===")
    rose = Flower("Rose", 15, 10, "red")
    rose.show()
    print("Rose has not bloomed yet")
    print("[asking the rose to bloom]")
    rose.show()
    rose.bloom()

    print("\n")

    print("=== Tree ===")
    oak = Tree("Oak", 200, 365, 5)
    oak.show()
    print("[asking the oak to produce shade]")
    oak.produce_shade()

    print("\n")

    print("=== Vegetable ===")
    tomato = Vegetable("Tomato", 5, 10, "April", 0)
    tomato.show()
    print("[make tomato grow and age for 20 days]")

    for i in range(20):
        tomato.grow()
        tomato.age()

    tomato.show()
