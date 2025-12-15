from merge_k_lists import merge_k_lists

def main():
    """
    Demonstrates the usage of the merge_k_lists function.
    """

    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)


    print("--- Merging K Sorted Lists ---")
    print(f"Input Lists: {lists}")
    print(f"Merged Sorted List: {merged_list}\n")

if __name__ == '__main__':
    main()