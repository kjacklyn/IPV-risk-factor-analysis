import pandas as pd
import numpy as np


# =====================================================
# PROJECT 1 FUNCTIONS
# =====================================================

def create_dataset():
    """
    Original Project 1 hypothetical IPV dataset.
    """

    data = {
        "Participant": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
        "Support_Score": [8, 7, 6, 5, 4, 3, 8, 2, 7, 5],
        "Stress_Score": [3, 4, 5, 6, 7, 9, 2, 8, 3, 6]
    }

    return pd.DataFrame(data)


def calculate_statistics(df):

    sample_size = len(df)

    avg_support = df["Support_Score"].mean()

    avg_stress = df["Stress_Score"].mean()

    correlation = df["Support_Score"].corr(
        df["Stress_Score"]
    )

    return {
        "sample_size": sample_size,
        "avg_support": avg_support,
        "avg_stress": avg_stress,
        "correlation": correlation
    }


def interpret_results(correlation, sample_size):

    if correlation < -0.7:

        return (
            f"In this hypothetical sample of "
            f"{sample_size} participants, "
            f"higher social support was associated "
            f"with lower stress."
        )

    elif correlation > 0.7:

        return (
            f"In this hypothetical sample of "
            f"{sample_size} participants, "
            f"higher social support was associated "
            f"with higher stress."
        )

    else:

        return (
            f"In this hypothetical sample of "
            f"{sample_size} participants, "
            f"the relationship between support "
            f"and stress was relatively weak."
        )


def save_results(stats, interpretation):

    results = pd.DataFrame({
        "Statistic": [
            "Sample Size",
            "Average Support Score",
            "Average Stress Score",
            "Correlation",
            "Interpretation"
        ],
        "Value": [
            stats["sample_size"],
            stats["avg_support"],
            stats["avg_stress"],
            stats["correlation"],
            interpretation
        ]
    })

    results.to_csv(
        "results/ipv_summary.csv",
        index=False
    )


# =====================================================
# PROJECT 2 FUNCTIONS
# Parallel Monte Carlo IPV Risk Simulation
# =====================================================

def generate_participant():
    """
    Generate one hypothetical individual's
    IPV-related predictive factors.
    """

    return {
        "support_score":
            np.random.randint(1, 11),

        "financial_stress":
            np.random.randint(1, 11),

        "housing_instability":
            np.random.randint(1, 11),

        "mental_health_burden":
            np.random.randint(1, 11),

        "prior_ipv_exposure":
            np.random.randint(0, 2)
    }


def calculate_risk_score(person):
    """
    Calculate predicted IPV-related stress risk.

    Higher scores indicate greater predicted
    stress burden.
    """

    risk_score = (
        (-0.30 * person["support_score"])
        + (0.30 * person["financial_stress"])
        + (0.20 * person["housing_instability"])
        + (0.15 * person["mental_health_burden"])
        + (0.25 * person["prior_ipv_exposure"])
    )

    return risk_score


def classify_risk(score):
    """
    Categorize simulated risk levels.
    """

    if score < 2:
        return "Low"

    elif score < 5:
        return "Moderate"

    else:
        return "High"


def simulate_population(population_size):
    """
    Run a Monte Carlo simulation for a
    specified population size.
    """

    risk_scores = []

    risk_levels = {
        "Low": 0,
        "Moderate": 0,
        "High": 0
    }

    for _ in range(population_size):

        person = generate_participant()

        score = calculate_risk_score(person)

        category = classify_risk(score)

        risk_scores.append(score)

        risk_levels[category] += 1

    results = {
        "population_size": population_size,
        "average_risk": np.mean(risk_scores),
        "minimum_risk": np.min(risk_scores),
        "maximum_risk": np.max(risk_scores),
        "low_risk_count": risk_levels["Low"],
        "moderate_risk_count": risk_levels["Moderate"],
        "high_risk_count": risk_levels["High"]
    }

    return results


def save_simulation_results(results):
    """
    Save Project 2 simulation results.
    """

    output = pd.DataFrame({
        "Metric": [
            "Population Size",
            "Average Risk Score",
            "Minimum Risk Score",
            "Maximum Risk Score",
            "Low Risk Count",
            "Moderate Risk Count",
            "High Risk Count"
        ],
        "Value": [
            results["population_size"],
            results["average_risk"],
            results["minimum_risk"],
            results["maximum_risk"],
            results["low_risk_count"],
            results["moderate_risk_count"],
            results["high_risk_count"]
        ]
    })

    output.to_csv(
        "results/simulation_results.csv",
        index=False
    )