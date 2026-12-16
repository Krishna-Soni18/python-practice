"""Binary Search on the numbers 1 to 100."""
numbers = list(range(1, 101))

try:
    target = int(input("Enter number to find (1-100): "))
except ValueError:
    raise SystemExit("Please enter a whole number.")

if target < 1 or target > 100:
    print("Please enter a number between 1 and 100")
else:
    low, high = 0, len(numbers) - 1
    steps = 0
    found = False

    while low <= high:
        steps += 1
        mid = (low + high) // 2

        if numbers[mid] == target:
            print(f"Number Found: {target} (in {steps} steps)")
            found = True
            break
        elif numbers[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    if not found:
        print("Number not found.")
