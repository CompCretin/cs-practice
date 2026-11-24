from solution import (
    make_hours,
    vector_report,
    change_vector,
    cap_above,
    celsius_to_fahrenheit
)

assert make_hours() == [0, 3, 6, 9, 12, 15, 18, 21]

assert vector_report([0, 3, 6, 9, 12, 15, 18, 21]) == {
    "third": 6.0,
    "last": 21.0,
    "middle": [6.0, 9.0, 12.0, 15.0],
    "every_second": [0.0, 6.0, 12.0, 18.0],
    "reversed": [21.0, 18.0, 15.0, 12.0, 9.0, 6.0, 3.0, 0.0]
}

original = [0, 3, 6, 9, 12, 15, 18, 21]
assert change_vector(original) == [-1.0, 3.0, -1.0, 99.0, -1.0, 15.0, -1.0, 21.0]
assert original == [0, 3, 6, 9, 12, 15, 18, 21]

values = [12, 27, 19, 30]
assert cap_above(values, 25) == [12.0, 25.0, 19.0, 25.0]
assert values == [12, 27, 19, 30]

assert cap_above([5, 10, 15], 20) == [5.0, 10.0, 15.0]

assert celsius_to_fahrenheit([0, 10, 20, 100]) == [32.0, 50.0, 68.0, 212.0]
assert celsius_to_fahrenheit([]) == []

print("Все проверки пройдены!")