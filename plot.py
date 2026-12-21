import matplotlib.pyplot as plt
from train import read_dataset
from predict import load_parameters


def plot(dataset, theta0, theta1):
    km = [row["km"] for row in dataset]
    prices = [row["price"] for row in dataset]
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
    dataset = read_dataset()
    theta0, theta1 = load_parameters()

    plot(dataset, theta0, theta1)


if __name__ == "__main__":
    main()
