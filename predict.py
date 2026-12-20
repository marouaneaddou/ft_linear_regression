import json

def load_parameters() :
    with open("thetas.json", "r") as file:
        data = json.load(file)
    return data["theta0"], data["theta1"]

def predict( theta0, theta1, km ):
    return round(theta0 + theta1 * km, 2)

def main():
    x = input("Enter a number:")
    try:
        km = float( x )
        theta0, theta1 = load_parameters()
        print( predict( theta0, theta1, km / 100000))
    except ValueError:
        print("Input is not a number")
    except FileNotFoundError:
        print("File not found")

if __name__ == "__main__":
    main()