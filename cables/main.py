from min_cost_to_connect_cables import min_cost_to_connect_cables

def main():
    """
    Demonstrates the usage of the min_cost_to_connect_cables function.
    """

    # Example 1
    cables_list_1 = [4, 3, 2, 6]
    # Optimal steps: (2+3=5, cost=5) -> (4+5=9, cost=9) -> (6+9=15, cost=15).
    # Total cost: 5 + 9 + 15 = 29.

    min_cost_1 = min_cost_to_connect_cables(cables_list_1.copy())

    print("--- Cable Connection Cost Minimization ---")
    print(f"Initial Cables 1: {cables_list_1}")
    print(f"Minimum Total Cost 1: {min_cost_1}\n")

    # Example 2 (with an odd number of cables)
    cables_list_2 = [10, 20, 30, 40, 50]
    # Optimal steps: (10+20=30, cost=30) -> (30+30=60, cost=60) ->
    # (40+50=90, cost=90) -> (60+90=150, cost=150).
    # Total cost: 30 + 60 + 90 + 150 = 330.

    min_cost_2 = min_cost_to_connect_cables(cables_list_2.copy())

    print(f"Initial Cables 2: {cables_list_2}")
    print(f"Minimum Total Cost 2: {min_cost_2}")

if __name__ == '__main__':
    main()