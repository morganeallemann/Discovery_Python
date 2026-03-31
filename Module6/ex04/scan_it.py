#!/usr/bin/env python3

import sys
import re

if (len(list(sys.argv)) != 3) :
    print("none")
else :
    match = re.findall(sys.argv[1], sys.argv[2])
    print(len(match))
