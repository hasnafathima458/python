a = [1, 2, 5, 3.5,]
# print(len(a))

# a.append(7)
# print(a)

# a.extend([8,7])
# print(a)

# a.insert(0,0)
# print(a)

# a.remove(2)
# print(a)

# a.pop()
# print(a)

# a.clear()
# print(a)

# print(a.index(1))

# a.count(3)
# print(a)

# a.reverse()
# print(a)

# b = a.copy()
# print(a)
# print(b)

# a.sort()
# print(a)

# b = sorted(a)
# print(a)
# print(b)

# num=[i for i in range(1,6)]
# print(num)

# num=[i**2 for i in range(1,6)]
# print(num)

# num=[i for i in range(1,10) if i % 2 == 0]
# print(num)

# num=[i**2 if i % 2 == 0 else i**3 for i in range(1,11)]
# print(num)

# num=[1,2,2,3,4,4,5,6]
# even_set={x for x in num if x % 2 == 0}
# print(even_set)

# a=[2,4,10,5.5,11,-1,0,-34]
# numbers=[i for i in a if i > 0]
# print(numbers)

# numbers=[i for i in range(1,21)]
# print(numbers)

# numbers=[i for i in range(1,16) if i % 2 != 0]
# print(numbers)

# numbers=[-5,2,-8,4,0]
# a=[i for i in numbers if i < 0]
# print(a)

# a=[i**2 for i in range(1,11)]
# print(a)

# b=[1,2,3,5,6,11,44,22,33,7]
# c=[i**2 if i % 2 == 0 else i**3 for i in b]
# print(c)

d=["app","hasna","kit","lemon","ballooon","web"]
b=[i for i in d if len(i)>4]
print(b)