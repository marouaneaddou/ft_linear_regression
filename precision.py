

import csv
import math 
from predict import load_parameters

def load_data():
    km = []
    prices = []
    with open("data.csv", "r") as f:
        data = csv.DictReader(f)
        for row in data:
            km.append( float( row['km']) )
            prices.append( float( row['price'] ) )
    return km, prices

def mae( km, prices, theta0, theta1, n ):
    total_error = 0
    for i in range(n):
        predicted = theta0 + theta1 * km[i]
        error = abs(prices[i] - predicted)
        total_error += error
    return total_error / n

def mse( km, prices, theta0, theta1, n ):
    total_error = 0
    for i in range(n):
        predicted = theta0 + theta1 * km[i]
        error = prices[i] - predicted
        total_error += error ** 2
    return total_error / n

def score( km, prices, theta0, theta1, n ):
    mean_price = sum(prices) / n
    ss_total = 0
    ss_residual = 0
    for i in range(n):
        predicted = theta0 + theta1 * km[i]
        ss_total += (prices[i] - mean_price) ** 2
        ss_residual += (prices[i] - predicted) ** 2
    if ss_total == 0:
        return 1.0 if ss_residual == 0 else 0.0
    return 1 - (ss_residual / ss_total)

def main():
    try:
        theta0, theta1 = load_parameters()
        km, prices = load_data()
        n = len(km)
        MSE = mse( km, prices, theta0, theta1, n )
        print("MAE --> ", mae( km, prices, theta0, theta1, n ))
        print( "MSE --> ", MSE)
        print( "RMSE --> ", math.sqrt(MSE))
        print( "R² Score: --> ", score( km, prices, theta0, theta1, n ))
    except FileNotFoundError as e:
        print("Please run the training program first.")
    
if __name__ == "__main__":
    main()