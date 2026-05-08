
def quick_sort(lst):
    if len(lst) <= 1:
        return lst

    pivot = lst[0]

    left = [x for x in lst[1:] if x <= pivot]
    right = [x for x in lst[1:] if x > pivot]

    return quick_sort(left) + [pivot] + quick_sort(right)

lst = [10, 7, 8, 9, 1, 5]

print("Original List:", lst)
print("Sorted List:", quick_sort(lst))