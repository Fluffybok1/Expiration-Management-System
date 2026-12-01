# Sort inventory records using the Merge Sort algorithm.


# Divide inventory into smaller groups for sorting.
def merge_sort(products):

    if len(products) <= 1:
        return products

    middle_index = len(products) // 2

    left_half = products[:middle_index]
    right_half = products[middle_index:]

    sorted_left = merge_sort(left_half)
    sorted_right = merge_sort(right_half)

    return merge(sorted_left, sorted_right)


# Combine sorted groups according to remaining days.
def merge(left_half, right_half):

    merged_list = []
    left_index = 0
    right_index = 0

    while (
        left_index < len(left_half)
        and right_index < len(right_half)
    ):

        if (
            left_half[left_index]["days_remaining"]
            <= right_half[right_index]["days_remaining"]
        ):

            merged_list.append(left_half[left_index])
            left_index += 1

        else:

            merged_list.append(right_half[right_index])
            right_index += 1

    merged_list.extend(left_half[left_index:])
    merged_list.extend(right_half[right_index:])

    return merged_list