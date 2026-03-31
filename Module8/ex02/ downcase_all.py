#!/usr/bin/env python3

import sys

def downcase_it(str):
    return(str.lower())

if (len(list(sys.argv)) < 2):
    print("none")
else:
    i = 0
    for argument in list(sys.argv):
        i += 1
        if i == len(list(sys.argv)):
            break
        print(downcase_it(sys.argv[i]))

