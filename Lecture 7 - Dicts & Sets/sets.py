empty_set = set()
print(type(empty_set))

empty_set = {} #dict
print(type(empty_set))

languages = {"Python", "Java", "C++", "JS", "C#"}
print("Java" in languages)
print(languages)

lst = [1, 2, 2, 3, 7, 9, 0, 3, 7, 10, 7, 2]
print(lst)

unique_nums = list(set(lst))
print(unique_nums)

nums = {1, 9, 7, 7, 1, 3, 3}
print(nums)


empty_set = set()
empty_set.add(1)
empty_set.add(1)
empty_set.add(1)
empty_set.add(1)
empty_set.add(1)

print(empty_set)

empty_set.update([1, 2, 3, 4, 5])
print(empty_set)


squares = {n**2 for n in range(1, 6)}
print(squares)


set1 = {1, 2, 3, 4, 5}
set2 = {3, 4, 5, 6, 7}

print(set1.union(set2))
print(set1 | set2)

inters = set1.intersection(set2)
print(inters)
print(set1 & set2)

set1.intersection_update(set2)
print(set1)
print(set2)

print(set1.difference(set2))
print(set1 - set2)
print(set2.difference(set1))

print(set1.symmetric_difference(set2))
print(set1 ^ set2)


empty_frozen = frozenset()
print(type(empty_frozen))

frozen_set = frozenset([1, 2, 3, 4, 5, 4])
print(frozen_set)

