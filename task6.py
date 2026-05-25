items = {
    "pizza":     {"cost": 50, "calories": 300},
    "hamburger": {"cost": 40, "calories": 250},
    "hot-dog":   {"cost": 30, "calories": 200},
    "pepsi":     {"cost": 10, "calories": 100},
    "cola":      {"cost": 15, "calories": 220},
    "potato":    {"cost": 25, "calories": 350},
}


def greedy_algorithm(items: dict, budget: int) -> dict:
    # Sort by calories/cost ratio descending
    sorted_items = sorted(
        items.items(),
        key=lambda x: x[1]["calories"] / x[1]["cost"],
        reverse=True,
    )
    chosen = []
    total_cost = 0
    total_calories = 0

    for name, info in sorted_items:
        if total_cost + info["cost"] <= budget:
            chosen.append(name)
            total_cost += info["cost"]
            total_calories += info["calories"]

    return {"items": chosen, "total_cost": total_cost, "total_calories": total_calories}


def dynamic_programming(items: dict, budget: int) -> dict:
    names = list(items.keys())
    costs = [items[n]["cost"] for n in names]
    calories = [items[n]["calories"] for n in names]
    n = len(names)

    # dp[i][w] = max calories using first i items with budget w
    dp = [[0] * (budget + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(budget + 1):
            dp[i][w] = dp[i - 1][w]
            if costs[i - 1] <= w:
                dp[i][w] = max(dp[i][w], dp[i - 1][w - costs[i - 1]] + calories[i - 1])

    # Reconstruct chosen items
    chosen = []
    w = budget
    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            chosen.append(names[i - 1])
            w -= costs[i - 1]

    total_cost = sum(items[name]["cost"] for name in chosen)
    total_calories = dp[n][budget]

    return {"items": chosen, "total_cost": total_cost, "total_calories": total_calories}


if __name__ == "__main__":
    budget = 100

    greedy = greedy_algorithm(items, budget)
    dp = dynamic_programming(items, budget)

    print(f"Budget: {budget}\n")
    print("Greedy algorithm:")
    print(f"  Items    : {greedy['items']}")
    print(f"  Cost     : {greedy['total_cost']}")
    print(f"  Calories : {greedy['total_calories']}")

    print("\nDynamic programming:")
    print(f"  Items    : {dp['items']}")
    print(f"  Cost     : {dp['total_cost']}")
    print(f"  Calories : {dp['total_calories']}")
