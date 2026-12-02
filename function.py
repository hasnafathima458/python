# def add(a,b):
#     return a+b
# print(add(4,5))

# def calculation(a,b,c=4):
#     return a+b-c
# print(calculation(50,b=20,c=10))    

# def add_numbers(*args):
#     print(args)
#     print(sum(args))
# add_numbers(10,20,30)
# add_numbers(5,10,15,20,25)

# def a(x,y):
#     return 0.5*x*y
# result=a(2,3)
# print(result)  

# a=lambda x,y:0.5*x*y
# a=a(2,3)
# print(a)

# li=[1,2,3,4]
# output=list(map(lambda x:x**3,li))
# print(output)

# li=[1,2,3,4]
# output=list(filter(lambda x:x%2!=0,li))
# print(output)

# students=[("sneha",60),("rahul",70),("amit",90)]
# result=sorted(students,key=lambda student: student[1])
# print(result)

# def fact(n):
#     if n<=1:
#         return n
#     return n*fact(n-1)
# print(fact(5)) 

# def fib(n):
#     if n <=1:
#         return n
#     return fib(n-1)+fib(n-2)
# for i in range(7):
#     print(fib(i),end=" ")     


# difference=lambda a, b: abs(a-b)
# print(difference(10,5))
# print(difference(5,10))

# numbers=[1,2,3,4,5]
# result=list(map(lambda x: str(x),numbers))
# print(result)

# a=lambda c, h: 0.5*c*h
# print(a(10,6))

# numbers=[15,23,25,35,33,42,65]
# result=list(filter(lambda x: x % 10 == 5,numbers))
# print(result)

# numbers=[1,3,4,5,6,7]
# result=list(map(lambda x:x+10,numbers))
# print(result)

# a=[(1,30),(2,10),(3,20)]
# result=sorted(a,key=lambda x:x[1])
# print(result)

# check=lambda text:'a' in text
# print(check("apple"))
# print(check("book"))

# multiply=lambda a,b,c:a*b*c
# print(multiply(2,3,4))

# words=["madam","rose","bit","level"]
# result=list(filter(lambda x:x==x[::-1],words))
# print(result)

# students=[{"name":"anu"},{"name":"lillus"},{"name":"ramun"},{"name":"appu"}]
#           //    students.sort(key=lambda x:len(x["name"]))
#          //      print(students)
# result=sorted(students,key=lambda x:len(x["name"]))
# print(result)

# check=lambda x: 10 <= x <= 50
# print(check(24))
# print(check(67))

# numbers=[1,2,3,4,5]
# result=reduce(lambda a,b: a*b,numbers)    //
# print(result)

# words=["hai","wild","python","hello"]
# result=list(map(lambda x:x.capitalize(),words))
# print(result)

# numbers=[1,2,3,4,5,6,7,8,9,10]
# prime=lambda x: x > 1 and all(x % i != 0 for i in range(2, int(x**0.5)+1))
# result=list(filter(prime,numbers))
# print(result)

price=[100,234,550,600,789]
result=list(map(lambda x:f"₹{x}",price))
print(result)