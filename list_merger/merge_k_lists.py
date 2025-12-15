import heapq

def merge_k_lists(lists: list[list[int]]) -> list[int]:
    """
    Merges k sorted lists into a single sorted list using a min-heap.

    The heap stores tuples of (value, list_index, element_index) to track
    the smallest available element from each list.

    Args:
        lists: A list of k sorted lists of integers.

    Returns:
        A single list containing all elements in sorted order.
    """

    min_heap = []
    merged_list = []

    # Initialization: Push the first element from each non-empty list into the heap.
    for list_index, current_list in enumerate(lists):
        if current_list:
            value = current_list[0]
            element_index = 0
            heapq.heappush(min_heap, (value, list_index, element_index))

    while min_heap:
        value, list_index, element_index = heapq.heappop(min_heap)

        merged_list.append(value)

        next_element_index = element_index + 1
        current_list = lists[list_index]

        if next_element_index < len(current_list):
            next_value = current_list[next_element_index]
            heapq.heappush(min_heap, (next_value, list_index, next_element_index))

    return merged_list
