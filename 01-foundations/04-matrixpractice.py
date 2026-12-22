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
