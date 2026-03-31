#!/usr/bin/env python3

first_array = [2, 8, 9, 48, 8, 22, -12, 2]
second_array = []

for i in range (len(first_array)) :
    if (first_array[i] > 5):
        second_array.append(first_array[i] + 2)

setnumber = set(second_array)


print(f"First array: {first_array}")
print(f"Second array: {setnumber}")
