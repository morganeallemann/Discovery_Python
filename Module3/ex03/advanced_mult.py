#!/usr/bin/env python3

number = 0
multiple = 0
resultat = 0

while(number <= 10) :
    print(f"Table of {number} : ", end=" ")
    while (multiple <= 12) :
        resultat = multiple * number
        print(resultat, end=" ")
        multiple += 1
    number += 1
    multiple = 0
    print()
