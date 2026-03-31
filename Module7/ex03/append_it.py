#!/usr/bin/env python3

import sys

if (len(list(sys.argv)) < 2):
    print("none")
else:
    i = 1;
    modif = ""
    for argument in list(sys.argv):
        if (sys.argv[i].find("ism") > 0):
            i += 1
        else :
            modif = sys.argv[i] + "ism "
            print(modif)
            i += 1
        if (i > len(list(sys.argv)) - 1):
            break

