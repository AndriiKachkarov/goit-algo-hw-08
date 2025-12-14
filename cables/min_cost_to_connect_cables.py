import heapq

def min_cost_to_connect_cables(cables: list[int]) -> int:
    """
    Calculates the minimum total cost required to connect all cables.

    This implements a greedy approach using a min-heap (priority queue) 
    to always select the two shortest available cables for connection.
    The cost of connection is the sum of the two cable lengths.

    Args:
        cables: A list of initial cable lengths.

    Returns:
        The minimum total cost of all connections.
    """

    heapq.heapify(cables)

    total_cost = 0

    while len(cables) > 1:
        first = heapq.heappop(cables)
        second = heapq.heappop(cables)

        new_cable_length = first + second
        new_cable_cost = new_cable_length

        total_cost += new_cable_cost

        heapq.heappush(cables, new_cable_length)

    return total_cost