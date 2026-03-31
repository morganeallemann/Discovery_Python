#!/usr/bin/env python3

number_input = input("Enter a number less than 25 : ")
i = int(number_input)

if number_input > '25':
    print("Error")

else :
    while (i <= 25) :
        print(f"Inside the loop, my variable is {i}")
        i += 1

