import matplotlib.pyplot as plt
from evaluate import load_data
from predict import load_parameters


def plot(km, prices, theta0, theta1):
    plt.scatter(km, prices, label="Actual data")

    points = [min(km), max(km)]
    predicted = [
        theta0 + theta1 * (points[0] / 100000),
        theta0 + theta1 * (points[1] / 100000)
    ]

    plt.plot(points, predicted, color="red", label="Predicted prices")
    plt.xlabel("Mileage (km)")
    plt.ylabel("Price")
    plt.title("Linear Regression")
    plt.legend()
    plt.grid(True)

    plt.savefig("regression.png")
    plt.close()


def main():
    km, prices = load_data()
    theta0, theta1 = load_parameters()

    plot(km, prices, theta0, theta1)


if __name__ == "__main__":
    main()
