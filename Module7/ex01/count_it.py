#!/usr/bin/env python3

import sys

if (len(list(sys.argv)) < 2):
    print("none")
else:
    lenParam = len(list(sys.argv)) - 1
    print(f"Parameters: {lenParam}")
    i = 1;
    for argument in list(sys.argv):
        lenWord = len(sys.argv[i])
        print(f"{sys.argv[i]} : {lenWord}")
        i += 1
        if (i > lenParam):
            break

