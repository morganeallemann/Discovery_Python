#!/usr/bin/env python3

number_input = input("Enter a number : \n")

number = int(number_input)
multiple = 0



while(multiple < 10) :
    resultat = multiple * number
    print(f"{multiple} x {number_input} = {resultat}")
    multiple += 1
