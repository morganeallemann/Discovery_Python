#!/usr/bin/env python3

import sys

if(len(sys.argv) > 1) :
    listOfNumbers = list(sys.argv[1])
    lenList = len(listOfNumbers) - 1
    print(f"Number of parameters: {lenList}")
else :
    print(0)
