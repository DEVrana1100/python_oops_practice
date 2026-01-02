class Car:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_info(self):
        print(f"Brand: {self.brand}")
        print(f"Model: {self.model}")
        print(f"Year: {self.year}")

# Taking input from user
brand = input("WHAT IS THE BRAND OF THE CAR: ")
model = input("WHAT IS THE MODEL OF THE CAR: ")
year = input("WHAT IS THE YEAR OF THE CAR: ")

# Creating object
company_car = Car(brand, model, year)

# Calling method
company_car.display_info()

# Create another car
car2 = Car("Tesla", "Model 3", 2023)
car2.display_info()
