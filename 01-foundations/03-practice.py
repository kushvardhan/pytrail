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
