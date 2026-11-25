#  a={1,2,3,2,1}
# print(a)

# a = set()  //
# print(a)  //
# empty_set = set()
# print(empty_set)

# a.add(100)
# print(a)

# a.update([101,102])
# print(a)
# b = {22,33,44,55}
# a.update(b)
# print(a)

# a.remove(2)
# print(a)

# a.discard(7)
# print(a)

# a.pop()
# print(a)
# b = a.pop()
# print(b)
# print(a)

# a.clear()
# print(a)

# b = a.copy()
# print(a)
# print(b)

# c = {"f",9,"i",77}
# print(a.union(c))
# d = {12,13,14,15}
# e = a.union(d)
# print(e)

# b = {"e","f","g"}
# c = {44,66,77,88}
# d = {2,"o","sasi",10}
# e = a.union(b,c,d)
# e = a | b | c | d   //or use this
# print(e)

# b = {8,2,10,1}
# e = a.intersection(b)   //or use this
# print(e)
# print(a & b)

# e = {6,7,2,9}
# f = a.difference(e)   //or use this
# print(f)     //or use this
# # print(a - e)

# b = {3,2,7,9,}
# e = a.symmetric_difference(b)  //or use this
# print(e)     //or use this
# print(a ^ b)

# numbers=[1,2,3,4,5,6]
# result={num for num in numbers}
# print(result)

# numbers=[1,2,2,3,4,4,5]
# even_set={x for x in numbers if x % 2 == 0}
# print(even_set)


# find unique letters
# words={"apple","anar","carrot","banana","sira"}
# first_letter={word[0] for word in words}
# print(first_letter)

# a={i for i in range(1,11)}
# print(a)

# b={i for i in range(1,21) if i % 2 == 0}
# print(b)

# c={i for i in range(1,16) if i % 2 != 0}
# print(c)

# d={i**2 for i in range(1,11)}
# print(d)

# numbers=[2,5,7,3,9,1,8]
# result={num for num in numbers if num > 5}
# print(result)

# numbers=[1,2,2,3,4,4,5,5]
# result={num for num in numbers}
# print(result)

# numbers=[-5,2,-8,4,0,7,-1]
# result={num for num in numbers if num > 0}
# print(result)

# numbers={i**3 for i in range(1,6)}
# print(numbers)

# words=["apple","banana","orange","ant","ball"]
# first_letter={word[0] for word in words}
# print(first_letter)

# word="comprehension"
# result={ch for ch in word if ch in "aeiou"}
# print(result)

numbers=[-3,2,-5,4,6,-1]
result={i**2 for i in numbers if i > 0}
print(result)