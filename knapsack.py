def knapsack_01_dp(weights, profits, capacity):
    n = len(weights)
    
    dp = [[0] * (capacity + 1) for _ in range(n + 1)]
    for i in range(1, n + 1):
        for w in range(capacity + 1):
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    dp[i - 1][w],
                    dp[i - 1][w - weights[i - 1]] + profits[i - 1]
                )
            else:
                dp[i][w] = dp[i - 1][w]

    w = capacity
    selected_items = []
    total_weight = 0

    for i in range(n, 0, -1):
        if dp[i][w] != dp[i - 1][w]:
            selected_items.append(items_name[i - 1])
            w -= weights[i - 1]
            total_weight += weights[i - 1]

    selected_items.reverse()
    return dp[n][capacity], selected_items, total_weight

items_name = [
    "Lukisan kanvas besar",
    "Patung kayu modern",
    "Fotografi hitam putih",
    "Instalasi cahaya",
    "Seni tekstil",
    "Lukisan cat air",
    "Seni kaca patri",
    "Sketsa klasik",
    "Kolase daur ulang",
    "Mini mural portable"
]
weights = [8, 7, 4, 9, 6, 5, 7, 3, 6, 5]
profits = [20, 18, 10, 23, 15, 13, 19, 8, 14, 14]
capacity = 35
max_profit, items, total_weight = knapsack_01_dp(weights, profits, capacity)
print("Nilai maksimum:", max_profit)
print("Karya seni terpilih:")
for item in items:
    print("-", item)
print("Total kebutuhan ruang:", total_weight)
