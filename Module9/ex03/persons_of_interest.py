#!/usr/bin/env python3

def famous_births(birthdays):
    sorted_by_date = dict(sorted(birthdays.items(), key=lambda item: item[1]['date_of_birth']))
    for valeur in sorted_by_date.values():
        str = []
        for val in valeur.values():
            str.append(val)
        print(f"{str[0]} is a great scientist born in {str[1]}")

women_scientists = {
"ada": { "name": "Ada Lovelace", "date_of_birth": "1815" },
"cecilia": { "name": "Cecila Payne", "date_of_birth": "1900" },
"lise": { "name": "Lise Meitner", "date_of_birth": "1878" },
"grace": { "name": "Grace Hopper", "date_of_birth": "1906" }
}
famous_births(women_scientists)
