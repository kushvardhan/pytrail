# Matrix additon

def matrixAddition(A,B):
    result = []

    for i in range(len(A)):
        row = []

        for j in range(len(A[0])):
            row.append(A[i][j]+B[i][j])

        result.append(row)

    return result


def matrixMultiply(A, B):
    rows = len(A)
    cols = len(B[0])
    common = len(B)

    result = []

    for i in range(rows):
        row = []

        for j in range(cols):
            total = 0

            for k in range(common):
                total += A[i][k] * B[k][j]

            row.append(total)

        result.append(row)

    return result


A = [
    [1, 2],
    [3, 4]
]

B = [
    [5, 6],
    [7, 8]
]

print(f"Matrix additon: ",matrixAddition(A,B))


C = [
    [1, 2, 3],
    [4, 5, 6]
]

D = [
    [7, 8],
    [9, 10],
    [11, 12]
]

print(f"Matrix multiplication: ",matrixMultiply(C,D))


#  Find the Maximum Value in Each Column


def columnMax(A):
    result = []

    for j in range(len(A[0])):
        maximum = A[0][j]

        for i in range(len(A)):
            if A[i][j] > maximum:
                maximum = A[i][j]

        result.append(maximum)

    return result

E = [
    [1, 8, 3],
    [4, 2, 9],
    [7, 5, 6]
]

print(f"Maximum Value in Each Column: ",columnMax(E))


# Calculate Column-wise Mean

def columnMean(A):
    result = []

    for j in range(len(A[0])):
        total = 0

        for i in range(len(A)):
            total += A[i][j]

        result.append(total / len(A))

    return result

F = [
    [2, 4, 6],
    [4, 6, 8],
    [6, 8, 10]
]


print(f"Column-wise Mean: ",columnMean(F))
