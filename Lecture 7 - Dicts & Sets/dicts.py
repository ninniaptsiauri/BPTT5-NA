empty_dct = {}
print(type(empty_dct))

empty_dct = dict()
print(type(empty_dct))

scores = {
    "Python": 98, 
    "C#": 90, 
    "JS": 87
}

print(scores)
print(len(scores))


scores = dict(python=97, js=90, java=92)
print(scores)


person = {
    "name": "John",
    "age": 25,
    "city": "Tbilisi",
    "scores": [98, 86, 77],
    "is_active": True,
    "hobbies": ("coding", "skiing", "reading")
}

name = person["name"]
print(name)
print(person["scores"])
print(person['country'])

first_name = person.get('name')
print(first_name)

country = person.get('country', 'not found')
print(country)


scores = {
    "Python": 99,
    "Java": 78
}
print(scores)

scores["C++"] = 86
print(scores)

scores["Python"] = 100
print(scores)

scores.setdefault("C++", 86)
print(scores)

scores.setdefault("Python", 100)
print(scores)

scores.clear()
print(scores)

del scores["Java"]
print(scores)

lst = []

removed = scores.pop('Java')
# print(removed)

lst.append(removed)
print(lst)

removed_items = scores.popitem()
# print(removed_items)
language, score = removed_items
print(language)
print(score)


removed = scores.pop('C#', None)
print(removed)


scores = {
    "Python": 99,
    "Java": 87,
    "JS": 92
}

print(scores.keys())
print(scores.values())
print(scores.items())

print(len(scores))
print("Java" in scores)
print("C#" in scores)


scores = {
    "Python": 99,
    "Java": 87,
    "JS": 92
}

for i in scores:
    print(i)

for i in scores.values():
    print(i)

for i in scores:
    print(i, scores[i])

for key, value in scores.items():
    print(f'Key: {key}, Value: {value}')


lst = [n for n in range(1, 6) if n % 2 == 0]
lst = [n if n % 2 == 0 else f'not even - {n}' for n in range(1, 6)]
print(lst)

dct = {i: i ** 2 for i in range(1, 6)}
print(dct)



person = {
    "name": "Ana",
    "age": 23,
    "scores": {
        "Python": 99,
        "C#": 89
    }
}

print(person)
scores = person['scores']
print(scores)

python_score = scores['Python']
print(python_score)

print(person['scores']['Python'])


dct1 = {"name": "Ana", "age": 24}
dct2 = {"city": "Batumi", "name": "John"}

dct1.update(dct2)
print(dct1)

dct2.update(dct1)
print(dct2)