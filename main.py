import numpy as np
import matplotlib.pyplot as plt
import os

# ==================================================
# NUMERICAL METHODS CALCULATOR
# Equation: f(x) = x^2 - 2
# Exact root: sqrt(2)
# ==================================================

def f(x):
    return x**2 - 2


def df(x):
    return 2*x


TOLERANCE = 0.000001
MAX_ITERATIONS = 100

GRAPH_FOLDER = "graphs"
os.makedirs(GRAPH_FOLDER, exist_ok=True)


# ==================================================
# 1. BISECTION METHOD
# ==================================================

def bisection(a, b):

    if f(a) * f(b) >= 0:
        raise ValueError("Invalid interval. f(a) and f(b) must have opposite signs.")

    history = []
    root = None
    converged = False

    for i in range(1, MAX_ITERATIONS + 1):

        midpoint = (a + b) / 2
        error = (b - a) / 2

        root = midpoint

        history.append({
            "iteration": i,
            "root": root,
            "function_value": f(root),
            "error": error
        })

        if error <= TOLERANCE:
            converged = True
            break

        if f(a) * f(midpoint) < 0:
            b = midpoint
        else:
            a = midpoint

    return root, history, converged


# ==================================================
# 2. NEWTON-RAPHSON METHOD
# ==================================================

def newton_raphson(x):

    history = []
    root = x
    converged = False

    for i in range(1, MAX_ITERATIONS + 1):

        derivative = df(x)

        if abs(derivative) < 1e-12:
            raise ValueError("Derivative is too close to zero.")

        new_x = x - f(x) / derivative
        error = abs(new_x - x)

        root = new_x

        history.append({
            "iteration": i,
            "root": root,
            "function_value": f(root),
            "error": error
        })

        if error <= TOLERANCE and abs(f(root)) <= TOLERANCE:
            converged = True
            break

        x = new_x

    return root, history, converged


# ==================================================
# 3. SECANT METHOD
# ==================================================

def secant(x0, x1):

    history = []
    root = None
    converged = False

    for i in range(1, MAX_ITERATIONS + 1):

        denominator = f(x1) - f(x0)

        if abs(denominator) < 1e-12:
            raise ValueError("Division by zero in Secant Method.")

        new_x = x1 - f(x1) * (x1 - x0) / denominator
        error = abs(new_x - x1)

        root = new_x

        history.append({
            "iteration": i,
            "root": root,
            "function_value": f(root),
            "error": error
        })

        if error <= TOLERANCE and abs(f(root)) <= TOLERANCE:
            converged = True
            break

        x0 = x1
        x1 = new_x

    return root, history, converged


# ==================================================
# 4. DISPLAY ITERATION TABLE
# ==================================================

def display_table(history):

    print("\nITERATION TABLE")
    print("-" * 75)

    print(
        f"{'Iteration':<12}"
        f"{'Approx. Root':<20}"
        f"{'f(x)':<20}"
        f"{'Error':<20}"
    )

    print("-" * 75)

    for row in history:

        print(
            f"{row['iteration']:<12}"
            f"{row['root']:<20.10f}"
            f"{row['function_value']:<20.3e}"
            f"{row['error']:<20.3e}"
        )

    print("-" * 75)


# ==================================================
# 5. ERROR ANALYSIS
# ==================================================

def error_analysis(root, history, converged):

    exact_root = np.sqrt(2)

    absolute_error = abs(exact_root - root)
    residual = abs(f(root))

    print("\nERROR ANALYSIS")
    print("-" * 45)

    print(f"Exact Root       : {exact_root:.12f}")
    print(f"Approximate Root : {root:.12f}")
    print(f"Absolute Error   : {absolute_error:.3e}")
    print(f"Residual         : {residual:.3e}")
    print(f"Iterations       : {len(history)}")

    if converged:
        print("Convergence      : Tolerance reached")
    else:
        print("Convergence      : Maximum iterations reached")

    print("-" * 45)


# ==================================================
# 6. FUNCTION GRAPH
# ==================================================

def plot_function(root, method):

    x = np.linspace(0, 2.5, 500)
    y = f(x)

    plt.figure(figsize=(9, 5))

    plt.plot(x, y, label="f(x) = x² - 2")
    plt.axhline(0, linewidth=1)

    plt.scatter(
        root,
        f(root),
        label=f"Approximate root = {root:.8f}",
        zorder=3
    )

    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.title(f"{method} Method - Function Graph")
    plt.grid(True)
    plt.legend()

    plt.savefig(
        f"{GRAPH_FOLDER}/{method.lower().replace('-', '_')}_graph.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()


# ==================================================
# 7. CONVERGENCE GRAPH
# ==================================================

def plot_convergence(results):

    plt.figure(figsize=(9, 5))

    for method, result in results.items():

        history = result[1]

        errors = [row["error"] for row in history]

        plt.semilogy(
            range(1, len(errors) + 1),
            errors,
            marker="o",
            label=method
        )

    plt.xlabel("Iteration")
    plt.ylabel("Approximate Error (log scale)")
    plt.title("Convergence Comparison")
    plt.grid(True)
    plt.legend()

    plt.savefig(
        f"{GRAPH_FOLDER}/convergence_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()


# ==================================================
# 8. METHOD COMPARISON
# ==================================================

def compare_methods(results):

    print("\nCOMPARISON OF NUMERICAL METHODS")
    print("=" * 75)

    print(
        f"{'Method':<20}"
        f"{'Approx. Root':<20}"
        f"{'Iterations':<15}"
        f"{'Residual':<15}"
    )

    print("-" * 75)

    for method, result in results.items():

        root, history, converged = result

        print(
            f"{method:<20}"
            f"{root:<20.10f}"
            f"{len(history):<15}"
            f"{abs(f(root)):<15.3e}"
        )

    print("-" * 75)

    methods = list(results.keys())

    iterations = [
        len(results[method][1])
        for method in methods
    ]

    plt.figure(figsize=(8, 5))

    plt.bar(methods, iterations)

    plt.xlabel("Numerical Method")
    plt.ylabel("Number of Iterations")
    plt.title("Number of Iterations Comparison")
    plt.grid(axis="y")

    plt.savefig(
        f"{GRAPH_FOLDER}/method_comparison.png",
        dpi=300,
        bbox_inches="tight"
    )

    plt.show()
    plt.close()

    plot_convergence(results)


# ==================================================
# 9. MAIN PROGRAM
# ==================================================

def main():

    print("=" * 60)
    print("          NUMERICAL METHODS CALCULATOR")
    print("=" * 60)

    print("\nEquation: f(x) = x² - 2")
    print("Exact Root: √2 = 1.4142135624")

    print("\nSelect a Numerical Method:")
    print("1. Bisection Method")
    print("2. Newton-Raphson Method")
    print("3. Secant Method")
    print("4. Compare All Methods")
    print("5. Exit")

    choice = input("\nEnter your choice (1-5): ").strip()

    try:

        if choice == "1":

            root, history, converged = bisection(1, 2)
            method = "Bisection"

        elif choice == "2":

            root, history, converged = newton_raphson(1.5)
            method = "Newton-Raphson"

        elif choice == "3":

            root, history, converged = secant(1, 2)
            method = "Secant"

        elif choice == "4":

            results = {
                "Bisection": bisection(1, 2),
                "Newton-Raphson": newton_raphson(1.5),
                "Secant": secant(1, 2)
            }

            compare_methods(results)
            return

        elif choice == "5":

            print("\nThank you for using the calculator!")
            return

        else:

            print("\nInvalid choice. Please select 1 to 5.")
            return

        print("\nFINAL RESULTS")
        print("=" * 60)

        print(f"Method: {method}")
        print(f"Equation: f(x) = x² - 2")
        print(f"Approximate Root: {root:.12f}")

        display_table(history)

        error_analysis(root, history, converged)

        plot_function(root, method)

    except (ValueError, OverflowError) as error:

        print(f"\nCalculation Error: {error}")


# ==================================================
# RUN PROGRAM
# ==================================================

if __name__ == "__main__":
    main()