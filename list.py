a = [1, 2, 5, 3.5,]
# print(len(a))

# a.append(7)
# print(a)

a.append([6,7,8,10])
print(a)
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

# d=["app","hasna","kit","lemon","ballooon","web"]
# b=[i for i in d if len(i)>4]
# print(b)

# squares=[i**2 for i in range(1,101)]
# print(squares)

# word="HellO GuyZ"
# result=[ch for ch in word if ch.isupper()]
# print(result)

# numbers=[1,2,3,4,5,6,7]
# result=[i**2 if i % 2 == 0 else i for i in numbers]
# print(result)

# numbers=[1,2,3,4,5,6,7,8,9,10]
# result=[i**3 for i in numbers if i % 3 == 0]
# print(result)

# sentence="Apple and orange fruits is living under the tree"
# result=[word for word in sentence.split() if word[0].lower() in "aeiou"]
# print(result)

# words=["hello","python","google","world"]
# result=[word[::-1] for word in words]
# print(result)

# numbers=[1,None,20,34,None,12,None]
# result=[0 if i is None else i for i in numbers]
# print(result)

# items=[1,"hel",23,34,"google",35.6,-25]
# result=[i for i in items if type(i) == int]
# print(result)

# a=[1,2]
# b=["A","ha"]
# result=[(x,y) for x in a for y in b]
# print(result)

# matrix=[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]
# result=[matrix[i][i] for i in range(len(matrix))]
# print(result)

# ids = [1,2,3]
# names=["appu","allu","minnu"]
# result=[{"id": ids[i], "name": names[i]} for i in range(len(ids))]
# print(result)

# temperature=[10,22,30,45,55,41]
# result=["Hot" if t >= 30 else "Cold" for t in temperature]
# print(result)

# numbers=[10,23,34.5,"hai",-1]
# result=[str(i) for i in numbers if type(i)==int]
# print(result)