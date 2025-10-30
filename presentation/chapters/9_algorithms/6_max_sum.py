def max_sum_subarray(arr, k):
    n = len(arr)

    if k > n:
        return -1

    # Summe der ersten k Elemente
    current_sum = sum(arr[:k])
    max_sum = current_sum

    # Sliding Window
    for i in range(k, n):
        current_sum = current_sum - arr[i - k] + arr[i]

        if current_sum > max_sum:
            max_sum = current_sum

    return max_sum

# Beispiel verwenden
my_array = [2, 1, 5, 1, 3, 2]
k = 3
result = max_sum_subarray(my_array, k)
print(result)
