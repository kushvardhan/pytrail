#  Merge Overlapping Intervals

def merge(intervals):
    intervals.sort()
    result = []

    for start, end in intervals:
        if not result or result[-1][1] < start:
            result.append([start, end])
        else:
            result[-1][1] = max(result[-1][1], end)

    return result


intervals = [[1, 3], [2, 6], [8, 10], [15, 18]]
print(merge(intervals))


# linear search:

def linear_search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

arr = [10, 20, 30, 40, 50]
print(linear_search(arr, 30))

# binary search:

def binary_search(arr, target):
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    return -1

arr = [10, 20, 30, 40, 50]
print(binary_search(arr, 40))

# Find Peak Element

def find_peak(arr):
    low = 0
    high = len(arr) - 1

    while low < high:
        mid = (low + high) // 2

        if arr[mid] < arr[mid + 1]:
            low = mid + 1
        else:
            high = mid

    return low

arr = [1, 3, 5, 4, 2]
print(find_peak(arr))

# Find Minimum Element

def find_min(arr):
    low = 0
    high = len(arr) - 1

    while low < high:
        mid = (low + high) // 2

        if arr[mid] > arr[high]:
            low = mid + 1
        else:
            high = mid

    return arr[low]

arr = [4, 5, 6, 7, 1, 2, 3]
print(find_min(arr))

# count occurance:

def count_occurrences(arr, target):
    first = -1
    last = -1
    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            first = mid
            high = mid - 1
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    low = 0
    high = len(arr) - 1

    while low <= high:
        mid = (low + high) // 2

        if arr[mid] == target:
            last = mid
            low = mid + 1
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1

    if first == -1:
        return 0

    return last - first + 1

arr = [1, 2, 2, 2, 3, 4]
print(count_occurrences(arr, 2))
