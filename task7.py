import random
import matplotlib.pyplot as plt


# Analytical probabilities for two dice (number of ways / 36)
ANALYTICAL = {
    2: 1/36, 3: 2/36, 4: 3/36, 5: 4/36,  6: 5/36,
    7: 6/36, 8: 5/36, 9: 4/36, 10: 3/36, 11: 2/36, 12: 1/36,
}


def simulate(rolls: int = 1_000_000) -> dict:
    counts = {s: 0 for s in range(2, 13)}
    for _ in range(rolls):
        counts[random.randint(1, 6) + random.randint(1, 6)] += 1
    return {s: counts[s] / rolls for s in counts}


def print_table(mc: dict) -> None:
    print(f"{'Sum':>4} | {'MC Probability':>15} | {'Analytical':>12} | {'Diff':>8}")
    print("-" * 48)
    for s in range(2, 13):
        mc_p = mc[s]
        an_p = ANALYTICAL[s]
        print(f"{s:>4} | {mc_p:>14.2%}  | {an_p:>11.2%}  | {abs(mc_p - an_p):>7.4f}")


def plot(mc: dict) -> None:
    sums = list(range(2, 13))
    mc_vals = [mc[s] * 100 for s in sums]
    an_vals = [ANALYTICAL[s] * 100 for s in sums]

    x = range(len(sums))
    width = 0.4

    fig, ax = plt.subplots(figsize=(10, 5))
    ax.bar([i - width/2 for i in x], mc_vals, width, label="Monte Carlo", color="steelblue")
    ax.bar([i + width/2 for i in x], an_vals, width, label="Analytical", color="orange", alpha=0.8)

    ax.set_xticks(list(x))
    ax.set_xticklabels(sums)
    ax.set_xlabel("Sum")
    ax.set_ylabel("Probability (%)")
    ax.set_title("Two Dice - Monte Carlo vs Analytical probabilities (1 000 000 rolls)")
    ax.legend()
    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    random.seed(42)
    mc = simulate(1_000_000)
    print_table(mc)
    plot(mc)
