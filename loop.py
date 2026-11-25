# var=[1,2,3,4]
# for i in var:
#     print(i)
# for i in range(10):
#     print(i)    
# count=0
# while count <3:
#     print(count)
#     count += 1    
# a=[1,3,4,5]
# i=0
# sum=0
# while i < 5:
#     sum=sum+i
#     i += 1
# print(sum)

# a=[11,21,31,41]
# sum=0
# index=0
# while index < len(a):
#   sum+=a[index]
#   index+=1
# print(sum)

# n=5
# for i in range(n):
#     for j in range(i+1):
#         print("*",end=" ")
#     print()

# n=4
# for i in range(n):
#     for j in range(2*i+1):
#         print("*",end=" ")
#     print()   

# for i in range(1,6):
#     if i == 2:
#         continue
#     if i == 4:
#         break
#     print(i)      

# num=[1,2,3,5,6,7,9]
# odd=[]
# for n in num:
#     if n % 2 != 0:
#         odd.append(n)
# print(odd)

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

a=[2,4,10,5.5,11,-1,0,-34]
numbers=[i for i in a if i > 0]
print(numbers)