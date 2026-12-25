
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


if __name__ == "__main__":
    print("=== Garden Plant Growth ===")

    p1 = Plant("Rose", 25.0, 30)
    initial_height = p1.height

    p1.show()

    for day in range(1, 8):
        p1.grow()
        p1.age()
        print(f"=== Day {day} ===")
        p1.show()

    growth = round(p1.height - initial_height, 1)
    print(f"Growth this week: {growth}cm")
