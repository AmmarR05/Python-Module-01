
class Plant:
    def __init__(self, name, height, days_old):
        self.name = name
        self._height = 0
        self._days_old = 0
        self.set_height(height)
        self.set_age(days_old)

    def set_height(self, height):
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = height

    def get_height(self):
        return self._height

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
            f"{self.name}: {round(self._height, 1)}cm, "
            f"{self._days_old} days old"
        )

    def grow(self):
        self._height += 0.8

    def age(self):
        self._days_old += 1


if __name__ == "__main__":
    print("=== Garden Security System ===")

    rose = Plant("Rose", 15, 10)
    print(
        f"Plant created: Rose: {rose.get_height()}cm, "
        f"{rose.get_age()} days old\n"
    )

    rose.set_height(25)
    print("Height updated: 25cm")

    rose.set_age(30)
    print("Age updated: 30 days\n")

    rose.set_height(-5)
    rose.set_age(-2)

    print(
        f"\nCurrent state: Rose: {rose.get_height()}cm, "
        f"{rose.get_age()} days old"
    )
