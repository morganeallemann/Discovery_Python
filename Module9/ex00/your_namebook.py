#!/usr/bin/env python3

def array_of_names(persons):
    listOfName = []
    for cle, valeur in persons.items():
        fullName = cle.capitalize() + " " + valeur.capitalize()
        listOfName.append(fullName)
    return (listOfName)



personss = {
"jean": "valjean",
"grace": "hopper",
"xavier": "niel",
"fifi": "brindacier"
}
print(array_of_names(personss))
