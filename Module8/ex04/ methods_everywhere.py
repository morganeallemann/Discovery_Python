#!/usr/bin/env python3

import sys

def enlarge(word):
    lenWord = len(word)
    while(lenWord <= 8):
        word += "z"
        lenWord += 1
    print(word)

def shrink(word):
    cut = ""
    for i in range(0, 8):
        cut += word[i]
    print(cut)


if (len(list(sys.argv)) < 2):
    print("none")
else:
    i = 0
    for argument in list(sys.argv):
        i += 1
        if (i == len(list(sys.argv))):
            break
        if (len(sys.argv[i]) > 8):
            shrink(sys.argv[i])
        if (len(sys.argv[i]) < 8):
            enlarge(sys.argv[i])
        if (len(sys.argv[i]) == 8):
            print(sys.argv[i])
