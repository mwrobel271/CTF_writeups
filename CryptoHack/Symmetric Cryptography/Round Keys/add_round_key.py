state = [
    [206, 243, 61, 34],
    [171, 11, 93, 31],
    [16, 200, 91, 108],
    [150, 3, 194, 51],
]

round_key = [
    [173, 129, 68, 82],
    [223, 100, 38, 109],
    [32, 189, 53, 8],
    [253, 48, 187, 78],
]


#this function is the solution
def add_round_key(s, k):
    result = []
    for x in range(0, len(state[0])):
        row = []
        for y in range(0, len(state)):
            row.append(state[x][y] ^ round_key[x][y])
        result.append(row)

    return result

def matrix2bytes(matrix):
    return bytes(sum(matrix, []))

print(matrix2bytes(add_round_key(state, round_key)))

