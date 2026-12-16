"""Bubble Sort."""


def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:  # already sorted, stop early
            break
    return arr


try:
    n = int(input("Enter the number of elements: "))
    data = [int(input("Enter the number: ")) for _ in range(n)]
except ValueError:
    raise SystemExit("Please enter whole numbers only.")

print("Sorted List", bubble_sort(data))
