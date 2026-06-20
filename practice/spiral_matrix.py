def square_matrix(number):
    matrix = []
    for i in range(number):
        matrix.append([])
        for j in range(number):
            matrix[i].append(0)
    return matrix


def print_matrix(matrix):
    for i in range(len(matrix)):
        print(matrix[i])


def spiral_matrix(matrix):
    max_value = len(matrix)
    lower_value = 0
    end = pow(max_value, 2)
    count = 0

    while True:
        if count < end:
            for i in range(lower_value, max_value):  # MOVE: right
                count += 1
                matrix[lower_value][i] = count

            lower_value += 1
            max_value -= 1

            for i in range(lower_value, max_value + 1):  # MOVE: down
                count += 1
                matrix[i][max_value] = count

            lower_value -= 1

            for i in range(max_value - 1, lower_value - 1, -1):  # MOVE: left
                count += 1
                matrix[max_value][i] = count

            for i in range(max_value - 1, lower_value, -1):  # MOVE: up
                count += 1
                matrix[i][lower_value] = count

            lower_value += 1

        else:
            return matrix


matrix = spiral_matrix(square_matrix(10))
print_matrix(matrix)

