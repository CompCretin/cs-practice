from solution import (
    make_table,
    rectangle,
    replace_rectangle,
    matrix_vector_product,
    matrix_multiply,
    transpose_matrix,
    solve_system,
    tensor_channel_mean,
    point_distance
)

assert make_table(2, 3) == [[0, 1, 2], [3, 4, 5]]

assert rectangle(
    [[1, 2, 3], [4, 5, 6]],
    0, 2, 1, 3
) == [[2.0, 3.0], [5.0, 6.0]]

matrix = [[1, 2], [3, 4]]
assert replace_rectangle(matrix, 0, 1, 0, 2, 9) == [
    [9.0, 9.0],
    [3.0, 4.0]
]
assert matrix == [[1, 2], [3, 4]]

assert matrix_vector_product(
    [[1, 2], [3, 4]],
    [5, 6]
) == [17.0, 39.0]

assert matrix_multiply(
    [[1, 2], [3, 4]],
    [[5, 6], [7, 8]]
) == [[19.0, 22.0], [43.0, 50.0]]

assert transpose_matrix(
    [[1, 2, 3], [4, 5, 6]]
) == [[1.0, 4.0], [2.0, 5.0], [3.0, 6.0]]

assert solve_system(
    [[2, 1], [1, -1]],
    [7, 1]
) == [2.666667, 1.666667]

assert tensor_channel_mean(
    [[[3, 6, 9], [12, 15, 18]]]
) == [[6.0, 15.0]]

assert point_distance([0, 0], [3, 4]) == 5.0

print("Все проверки пройдены!")