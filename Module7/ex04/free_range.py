#!/usr/bin/env python3

import sys

if (len(list(sys.argv)) != 3):
    print("none")
else:
    smaller = int(sys.argv[1])
    higher = int(sys.argv[2]) + 1
    my_range = range(smaller, higher)
    my_true_range = []
    i = 0;

    for num in my_range:
        my_true_range.append(num)

    print(my_true_range)
