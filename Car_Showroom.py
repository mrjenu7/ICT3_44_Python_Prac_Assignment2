class SalaryLimitError(Exception):
    pass

class Car:
    def __init__(self, brand, model, price, fuel_type, transmission, color):
        self.brand = brand
        self.model = model
        self.price = price
        self.fuel_type = fuel_type
        self.transmission = transmission
        self.color = color

    def display_info(self):
        return (f"Brand: {self.brand}, Model: {self.model}, Price: ${self.price}, "
                f"Fuel Type: {self.fuel_type}, Transmission: {self.transmission}, Color: {self.color}")

class Showroom:

    def __init__(self):
        self.inventory = []

    def add_car(self, car):
        self.inventory.append(car)

    def view_cars(self):
        if not self.inventory:
            print("No cars available in the showroom.")
        else:
            print("\nAvailable Cars:")

            for idx, car in enumerate(self.inventory):
                print(f"{idx+1}.{car.brand} {car.model} - ${car.price}")

    def display_car_details(self, idx):
        if 0 <= idx < len(self.inventory):
            print("Car Details :")
            print(self.inventory[idx].display_info())
        else:
            print("Invalid car selection.")

    def buy_car(self, car, salary):
        if car.price > 1000000 and salary < 800000:
            raise SalaryLimitError("Sallary less than $800000 are not allowed to buy cars above $1000000.")
        self.add_car(car)
        print(f"{car.brand} {car.model} added to showroom.")

def main():
    s = Showroom()

    s.add_car(Car("KIA", "Saltos", 950000, "Petrol", "Manual", "Black"))
    s.add_car(Car("Honda", "Civic", 1200000, "Petrol", "Automatic", "White"))
    s.add_car(Car("Toyota", "Camry", 700000, "Hybrid", "Manual", "Red"))

    while True:
        print("\n --- Car Showroom Management ---")
        print("1. View Available Cars.")
        print("2. Display car Details.")
        print("3. Sell a Car.")
        print("4. Buy a new car for showroom.")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            s.view_cars()
        elif choice == "2":
            s.view_cars()
            idx = int(input("Select car number for details: "))
            s.display_car_details(idx)
        elif choice == "3":
            s.view_cars()
            idx = int(input("Select car to sell(number): "))
            if 0 <= idx < len(s.inventory):
                if s.inventory[idx].price > 1000000:
                    salary = int(input("Enter buyer's annual salary: "))
                    if salary < 800000:
                        print("Salary less than $800000 are not allowed to buy cars above 1000000.")
                        continue
                s.sell_car(idx)
            else:
                print("Invalid options.")
        elif choice == "4":
            brand = input("Enter brand: ")
            model = input("Enter model: ")
            price = input("Enter price: ")
            fuel = input("Enter fuel: ")
            transmission = input("Enter transmission: ")
            color = input("Enter Color: ")
            salary = int(input("Enter your annual income: "))

            try:
                new_car = Car(brand, model, price, fuel, transmission, color)
                s.buy_car(new_car, salary)

            except SalaryLimitError as e:
                print(e)
        elif choice == "5":
            print("Exiting Showroom Management System. ")
            break
        else:
            print("Invalid choice! ")
if __name__ == "__main__":
    main()
            
            

        
