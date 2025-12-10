class Human:
    def __init__(self, name="Human"):
        self.name = name

class Auto:
    def __init__(self, brand):
        self.brand = brand
        self.passengers = []

    def add_passenger(self, *args):
        for passenger in args:
            self.passengers.append(passenger)

    def print_passengers_names(self):
        if self.passengers != []:
            print(f"Names of {self.brand} passengers")
#print("Names of" + str(self.brand) + "passengers")
        for passenger in self.passengers:
            print(passenger.name)

        else:
            print(f"No passenger in {self.brand}")

Vlad = Human("Vlad")
Vasyl = Human("Vasyl")
Vlad1 = Human("Vlad1")
Vasyl1 = Human("Vasyl1")
car = Auto("Mercedes")

car.add_passenger(Vlad, Vasyl, Vasyl1, Vlad1)

car.print_passengers_names()