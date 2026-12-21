import json

def load_parameters() :
    with open("thetas.json", "r") as file:
        data = json.load(file)
    return data["theta0"], data["theta1"]

def predict( theta0, theta1, km ):
    return round(theta0 + theta1 * km, 2)

def main():
    try:
        km = float(input("Enter mileage (km): "))
        theta0, theta1 = load_parameters()
        print( predict( theta0, theta1, km / 100000))
    except ValueError:
        print("Invalid mileage. Please enter a valid number")
    except FileNotFoundError:
        print("Please run the training program first.")

if __name__ == "__main__":
    main()