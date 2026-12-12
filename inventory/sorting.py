
# Sort inventory records using the Merge Sort algorithm.


def merge_sort(products):
    """Divide inventory into smaller groups for sorting."""

    # Stop dividing when the list contains one or no elements.
    if len(products) <= 1:
        return products

    # Divide the inventory list into two smaller groups.
    middle_index = len(products) // 2
    left_half = products[:middle_index]
    right_half = products[middle_index:]

    # Recursively sort both groups before merging them.
    sorted_left = merge_sort(left_half)
    sorted_right = merge_sort(right_half)

    # Combine the two sorted groups into one ordered list.
    return merge(sorted_left, sorted_right)


def merge(left_half, right_half):
    """Combine sorted groups according to remaining days."""
    merged_list = []
    left_index = 0
    right_index = 0

    # Compare remaining days and select the product with the smaller value.
    while left_index < len(left_half) and right_index < len(right_half):
        if left_half[left_index]["days_remaining"] <= right_half[right_index]["days_remaining"]:
            merged_list.append(left_half[left_index])
            left_index += 1
        else:
            merged_list.append(right_half[right_index])
            right_index += 1

    # Add any remaining products after all comparisons are completed.
    merged_list.extend(left_half[left_index:])
    merged_list.extend(right_half[right_index:])

    return merged_list
