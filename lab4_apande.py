
"""
Program Name: Lab4_apande.py
Author: Aayush Pande
Purpose: Generate and visualize the first 5 and first 5000
        cubic numbers using matplotlib.
Starter Code: No starter code used.
Date: November 22, 2026
"""

import matplotlib.pyplot as plt


def plot_first_five():
    """Generate and save a plot of the first five cubes."""

    x = [1, 2, 3, 4, 5]
    y = [1, 8, 27, 64, 125]

    plt.figure()
    plt.plot(x, y, color="blue", linewidth=2, marker="o")

    plt.title("First 5 Cubes")
    plt.xlabel("Value")
    plt.ylabel("Cube of Value")
    plt.grid(True)

    plt.savefig("cubes_5.png")
    plt.close()


def plot_first_5000():
    """Generate and save a plot of the first 5000 cubes."""

    x = list(range(1, 5001))
    y = [number ** 3 for number in x]

    plt.figure()
    plt.plot(x, y, color="purple", linewidth=2)

    plt.title("First 5000 Cubes")
    plt.xlabel("Value")
    plt.ylabel("Cube of Value")
    plt.grid(True)

    plt.savefig("cubes_5000.png")
    plt.close()


def main():
    """Run both plotting functions."""

    plot_first_five()
    plot_first_5000()


if __name__ == "__main__":
    main()
