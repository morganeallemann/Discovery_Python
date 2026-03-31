#!/usr/bin/env python3

import sys

if (len(list(sys.argv)) < 2):
    print("none")

else :
    i = 1
    for argument in list(sys.argv):
        print(sys.argv[i])
        i += 1
        if (i == len(list(sys.argv))) :
            break;
