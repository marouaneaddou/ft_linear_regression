import csv
import json


def load_data() -> list[dict[str, float]]:
    dataset = []
    with open("data.csv", "r") as f:
        data = csv.DictReader(f)
        for row in data:
            dataset.append({
                'km': float(row['km']),
                'price': float(row['price']),
            })
    return dataset


def cost(theta0, theta1, dataset, length) -> float:
    sum_erros = 0.0
    for i in range(length):
        sum_erros += (
            dataset[i]['price'] -
            (theta0 + theta1 * (dataset[i]['km'] / 100000))
        ) ** 2
    return sum_erros / (2 * length)


def devivative_theta1(oldTheta0, oldTheta1, dataset, length) -> float:
    total = 0.0
    for i in range(length):
        total += (
            (oldTheta0 + oldTheta1 * (dataset[i]['km'] / 100000)) -
            dataset[i]['price']
        ) * (dataset[i]['km'] / 100000)
    return total / length


def devivative_theta0(oldTheta0, oldTheta1, dataset, length) -> float:
    total = 0.0
    for i in range(length):
        total += (
            oldTheta0 + oldTheta1 * (dataset[i]['km'] / 100000)
        ) - dataset[i]['price']
    return total / length


def gradient_descent(oldTheta0, oldTheta1, dataset, length) -> list[float]:
    l_rate = 0.1
    d_theta0 = oldTheta0 - (
        l_rate * devivative_theta0(oldTheta0, oldTheta1, dataset, length)
    )
    d_theta1 = oldTheta1 - (
        l_rate * devivative_theta1(oldTheta0, oldTheta1, dataset, length)
    )
    return [d_theta0, d_theta1]


def main():
    try:
        dataset = load_data()
        theta0 = 0.0
        theta1 = 0.0
        length = len(dataset)
        for i in range(1000):
            theta0, theta1 = gradient_descent(
                theta0, theta1, dataset, length
            )
            if i % 100 == 0:
                current_cost = cost(theta0, theta1, dataset, length)
                print(f"Iteration {i}: Cost = {current_cost}")
        parameters = {
            "theta0": theta0,
            "theta1": theta1
        }
        with open("parameters.json", "w") as f:
            json.dump(parameters, f, indent=4)
    except FileNotFoundError:
        print("File not found")


if __name__ == "__main__":
    main()
