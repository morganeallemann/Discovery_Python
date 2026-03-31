#!/usr/bin/env python3

import sys

if (len(list(sys.argv)) != 2):
    print("none")
else:
    src = sys.argv[1]
    nbOfZ = src.count("z")
    if (nbOfZ == 0):
        print("none")
    else:
        while (nbOfZ > 0):
            print("z", end= "")
            nbOfZ -= 1
        print()
