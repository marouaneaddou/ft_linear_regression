# ft_linear_regression

A machine learning project from the 42 curriculum that implements a simple linear regression algorithm from scratch using Python.

The objective is to predict the price of a car based on its mileage (km), using a dataset of historical car prices.

## Table of Contents

- [Description](#description)
- [Mathematical Concepts](#mathematical-concepts)
- [How It Works](#how-it-works)
- [Model Evaluation](#model-evaluation)
- [Project Structure](#project-structure)
- [Installation](#installation)
- [Usage](#usage)
- [Technologies](#technologies)
- [Learning Objectives](#learning-objectives)

## Description

Linear regression is a supervised machine learning algorithm used to predict continuous numerical values.

In this project, we implement a simple linear regression model with one input feature:

- **Input (X):** Car mileage in kilometers.
- **Output (Y):** Estimated car price.

The model learns the relationship between mileage and price using a training dataset.

The implementation is built from scratch without using machine learning libraries such as Scikit-learn.

## Mathematical Concepts

### 1. Linear Regression

The model uses the following equation:

**Predicted Price = theta0 + (theta1 × Mileage)**

Where:

- `Predicted Price`: Predicted price.
- `Mileage`: Car mileage.
- `theta0`: Intercept (bias).
- `theta1`: Slope (weight).

The objective is to find the optimal values of `theta0` and `theta1` that best fit the training data.

### 2. Cost Function (Mean Squared Error)

The cost function measures how far the model's predictions are from the actual values.

**Cost = (1 / 2m) × Sum of (Predicted Price - Actual Price)²**

Where:

- `m`: Number of training examples.
- `Predicted Price`: Predicted price.
- `Actual Price`: Actual price.

The objective is to minimize the cost function.

### 3. Gradient Descent

Gradient Descent is an optimization algorithm used to minimize the cost function by iteratively updating the model parameters.

The update rules are:

**theta0 = theta0 - (alpha × derivative_theta0)**

**theta1 = theta1 - (alpha × derivative_theta1)**

Where:

- `alpha`: Learning rate.
- `derivative_theta0`: Derivative of the cost function with respect to theta0.
- `derivative_theta1`: Derivative of the cost function with respect to theta1.

The parameters are updated iteratively until the model converges toward a minimum of the cost function.

## How It Works

The project follows three main steps:

### 1. Training

The training program:

1. Loads the dataset from a CSV file.
2. Initializes theta0 and theta1.
3. Calculates predictions using the linear regression equation.
4. Calculates the cost function.
5. Computes the derivatives.
6. Updates theta0 and theta1 using gradient descent.
7. Saves the learned parameters for future predictions.

### 2. Prediction

The prediction program:

1. Loads the trained parameters.
2. Receives a car mileage as input.
3. Applies the linear regression equation.
4. Returns the estimated car price.

### 3. Evaluation

The evaluation program measures the performance of the trained model using different metrics.

## Model Evaluation

### Mean Absolute Error (MAE)

MAE measures the average absolute difference between actual prices and predicted prices.

**MAE = (1 / m) × Sum of |Actual Price - Predicted Price|**

A lower MAE indicates that predictions are closer to actual prices on average.

### R² Score (Coefficient of Determination)

R² measures how well the model explains the variation in the actual prices.

**R² = 1 - (SS_res / SS_tot)**

Where:

- `SS_res`: Sum of squared prediction errors.
- `SS_tot`: Total variation around the mean of actual prices.

An R² value closer to 1 generally indicates a better fit.

## Project Structure

```text
ft_linear_regression/
│
├── data.csv
├── train.py
├── predict.py
├── evaluate.py
├── plot.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

### Requirements

- Python 3
- pip
- venv

### Clone the Repository

```bash
git clone https://github.com/marouaneaddou/ft_linear_regression.git
cd ft_linear_regression
```

### Create a Virtual Environment

```bash
python3 -m venv .venv
```

### Activate the Virtual Environment

**Linux / macOS:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

Make sure your virtual environment is activated before running the programs.

### 1. Train the Model

```bash
python3 train.py
```

Trains the model using the dataset and saves the learned parameters.

### 2. Predict a Car Price

```bash
python3 predict.py
```

Enter the mileage when prompted to get the estimated car price.

### 3. Evaluate the Model

```bash
python3 evaluate.py
```

Evaluates the model performance using MAE and R² metrics.

### 4. Visualize the Results

```bash
python3 plot.py
```

Generates a visualization of the dataset and the linear regression model to help understand how well the predicted values fit the actual data.

## Technologies

- **Python 3:** Main programming language.
- **CSV:** Dataset storage and reading.
- **Matplotlib:** Data visualization.
- **Flake8:** Python code linting.

## Learning Objectives

Through this project, the main learning objectives are:

- Understand the fundamentals of supervised machine learning.
- Implement linear regression from scratch.
- Understand cost functions and optimization.
- Apply derivatives to calculate gradients.
- Understand and implement gradient descent.
- Evaluate model performance using statistical metrics.
- Understand how a trained model can be saved and reused for predictions.
- Visualize data and understand the relationship between input features and predictions.