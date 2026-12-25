
class Plant:
    def __init__(self, name, height, days_old):
        self.name = name
        self.height = height
        self.days_old = days_old

    def show(self):
        print(
            f"{self.name}: {round(self.height, 1)}cm, "
            f"{self.days_old} days old"
        )

    def grow(self):
        self.height += 0.8

    def age(self):
        self.days_old += 1


def create_obj(name, height, days_old) -> Plant:
    return Plant(name, height, days_old)


if __name__ == "__main__":
    garden = [
        create_obj("Rose", 25.0, 30),
        create_obj("Oak", 200.0, 365),
        create_obj("Cactus", 5.0, 90),
        create_obj("Sunflower", 80.0, 45),
        create_obj("Fern", 15.0, 120),
    ]

    print("=== Plant Factory Output ===")

    for i in range(5):
        print("Created: ", end="")
        garden[i].show()
