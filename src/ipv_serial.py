"""
ipv_serial.py

Serial baseline implementation for Project 2:
Parallel Monte Carlo Simulation of Predictive Factors
Associated with IPV-Related Stress.

Runs on a single CPU core and records runtime.
"""

from time import perf_counter

from analysis import (
    simulate_population,
    save_simulation_results
)


def main():

    # Number of simulated individuals
    population_size = 1_000_000

    print("\nStarting Serial IPV Risk Simulation...")
    print(f"Population Size: {population_size:,}")

    start_time = perf_counter()

    results = simulate_population(population_size)

    end_time = perf_counter()

    runtime = end_time - start_time

    save_simulation_results(results)

    print("\nSimulation Results")
    print("-" * 40)

    print(f"Population Size:      {results['population_size']:,}")
    print(f"Average Risk Score:   {results['average_risk']:.4f}")
    print(f"Minimum Risk Score:   {results['minimum_risk']:.4f}")
    print(f"Maximum Risk Score:   {results['maximum_risk']:.4f}")

    print(f"Low Risk Count:       {results['low_risk_count']:,}")
    print(f"Moderate Risk Count:  {results['moderate_risk_count']:,}")
    print(f"High Risk Count:      {results['high_risk_count']:,}")

    print("\nPerformance")
    print("-" * 40)
    print(f"Runtime: {runtime:.4f} seconds")

    print("\nResults saved to:")
    print("results/simulation_results.csv")


if __name__ == "__main__":
    main()