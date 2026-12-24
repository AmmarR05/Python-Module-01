class Plant:
    def __init__(self, name, Height, age):
        self.name = name
        self.Height = Height
        self.age = age
    print("=== Garden Plant Registry ===")
    def show(self):
        print(f"{self.name}: {self.Height}cm, {self.age} days old")
if __name__ == "__main__":
    p1 = Plant("Rose",25,30)
    p2 = Plant("Sunflower",80,45)
    p3 = Plant("Cactus",15,120)
    p1.show()   
    p2.show()
    p3.show()