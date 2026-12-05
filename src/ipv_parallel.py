"""
ipv_parallel.py

Parallel Monte Carlo Simulation of Predictive Factors
Associated with IPV-Related Stress.

Usage:

python src/ipv_parallel.py 1
python src/ipv_parallel.py 2
python src/ipv_parallel.py 4
python src/ipv_parallel.py 8
python src/ipv_parallel.py 16
python src/ipv_parallel.py 32
"""

from multiprocessing import Pool
from time import perf_counter
import numpy as np
import pandas as pd
import sys

from analysis import (
    generate_participant,
    calculate_risk_score,
    classify_risk
)


def simulate_chunk(chunk_size):
    """
    Worker process.

    Simulates a subset of the population and
    returns summary statistics.
    """

    total_risk = 0.0

    low_count = 0
    moderate_count = 0
    high_count = 0

    min_risk = float("inf")
    max_risk = float("-inf")

    for _ in range(chunk_size):

        person = generate_participant()

        score = calculate_risk_score(person)

        total_risk += score

        min_risk = min(min_risk, score)
        max_risk = max(max_risk, score)

        category = classify_risk(score)

        if category == "Low":
            low_count += 1

        elif category == "Moderate":
            moderate_count += 1

        else:
            high_count += 1

    return {
        "count": chunk_size,
        "total_risk": total_risk,
        "min_risk": min_risk,
        "max_risk": max_risk,
        "low": low_count,
        "moderate": moderate_count,
        "high": high_count
    }


def run_parallel_simulation(population_size, n_cores):

    chunk_size = population_size // n_cores

    chunks = [chunk_size] * n_cores

    with Pool(processes=n_cores) as pool:

        worker_results = pool.map(
            simulate_chunk,
            chunks
        )

    total_count = 0
    total_risk = 0.0

    low_count = 0
    moderate_count = 0
    high_count = 0

    min_risk = float("inf")
    max_risk = float("-inf")

    for result in worker_results:

        total_count += result["count"]
        total_risk += result["total_risk"]

        low_count += result["low"]
        moderate_count += result["moderate"]
        high_count += result["high"]

        min_risk = min(
            min_risk,
            result["min_risk"]
        )

        max_risk = max(
            max_risk,
            result["max_risk"]
        )

    average_risk = total_risk / total_count

    return {
        "population_size": total_count,
        "average_risk": average_risk,
        "minimum_risk": min_risk,
        "maximum_risk": max_risk,
        "low_risk_count": low_count,
        "moderate_risk_count": moderate_count,
        "high_risk_count": high_count
    }
def save_parallel_results(results, runtime, n_cores):

    output = pd.DataFrame({
        "Metric": [
            "Population Size",
            "Average Risk Score",
            "Minimum Risk Score",
            "Maximum Risk Score",
            "Low Risk Count",
            "Moderate Risk Count",
            "High Risk Count",
            "Runtime Seconds",
            "Core Count"
        ],
        "Value": [
            results["population_size"],
            results["average_risk"],
            results["minimum_risk"],
            results["maximum_risk"],
            results["low_risk_count"],
            results["moderate_risk_count"],
            results["high_risk_count"],
            runtime,
            n_cores
        ]
    })

    output.to_csv(
        f"results/parallel_results_{n_cores}_cores.csv",
        index=False
    )


def main():

    if len(sys.argv) != 2:
        print("Usage: python src/ipv_parallel.py <num_cores>")
        sys.exit(1)

    n_cores = int(sys.argv[1])

    population_size = 1_000_000

    print("\nStarting Parallel IPV Risk Simulation...")
    print(f"Population Size: {population_size:,}")
    print(f"Core Count: {n_cores}")

    start_time = perf_counter()

    results = run_parallel_simulation(
        population_size,
        n_cores
    )

    end_time = perf_counter()

    runtime = end_time - start_time

    save_parallel_results(
        results,
        runtime,
        n_cores
    )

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
    print(f"results/parallel_results_{n_cores}_cores.csv")


if __name__ == "__main__":
    main()