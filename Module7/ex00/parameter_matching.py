#!/usr/bin/env python3

import sys

if (len(list(sys.argv)) != 2):
    print("none")
else:
    match = input("What was the parameter? ")
    if (match == sys.argv[1]):
        print("Good job!")
    else:
        print("Nope, sorry...")
