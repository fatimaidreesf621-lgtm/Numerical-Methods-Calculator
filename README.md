# Numerical Methods Calculator Using Python

## Project Overview

This project implements three numerical root-finding methods in Python to solve the nonlinear equation:

**f(x) = x² - 2**

The main objective is to understand and compare numerical techniques used to find approximate solutions of nonlinear equations.

## Numerical Methods Implemented

1. **Bisection Method**
   - Finds an approximate root using interval division.
   - Requires an interval with opposite signs at its endpoints.

2. **Newton-Raphson Method**
   - Uses the derivative of a function to approximate its root.
   - Demonstrates rapid convergence.

3. **Secant Method**
   - Uses two initial approximations.
   - Finds roots without explicitly calculating derivatives.

## Project Features

- Approximate root calculation.
- Iteration tables for each method.
- Absolute error and residual analysis.
- Function visualization using graphs.
- Convergence comparison.
- Comparison of iteration counts.
- Numerical accuracy analysis.

## Mathematical Background

The equation used in this project is:

**f(x) = x² - 2**

Its positive exact root is:

**√2 ≈ 1.4142135624**

The numerical methods calculate an approximate value of this root.

## Technologies Used

- Python
- NumPy
- Matplotlib

## Project Structure

```text
Numerical Methods Calculator/
│
├── main.py
├── README.md
├── requirements.txt
└── graphs/
```

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## How to Run

Run the following command in the terminal:

```bash
python main.py
```

Select a numerical method from the menu or choose the comparison option to analyse all three methods.

## Learning Outcomes

- Practical implementation of numerical analysis concepts.
- Understanding iterative root-finding algorithms.
- Analysis of convergence and numerical errors.
- Mathematical visualization using Python.
- Comparison of numerical algorithms.

## Author

B.S. Mathematics Graduate