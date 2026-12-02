# a=5
# b=5.5
# c="hello"
# d=[1,2,3]
# e=(1,2,3)
# f=range(6)
# g={"id":1}
# h={3,4}
# i=True
# j=None
# print(type(a))
# print(type(b))
# print(type(c))
# print(type(d))
# print(type(e))
# print(type(f))
# print(type(g))
# print(type(h))
# print(type(i))
# print(type(j))


# file=open("new.txt","r")
# print(file)

# file=open("sample.txt","w")
# file.close()

# import os 
# with open("text.txt","w") as f:
#     f.write("hello")
# with open("text.txt","r") as f:
#     print(f.read())
# os.remove("text.txt")    

# try:
#     # x=10/0
#      b=10/2
# except ZeroDivisionError:
#     print("error")
# else:
#     print("success")
# finally:
#     print("cleanup")


# class InvalidAgeErro(Exception):
#     pass
# def check_age(age):
#     if age<18:
#         raise InvalidAgeErro("Age must be 18+")
#     print("eligilble") 
# check_age(15) 

# file=open("new.txt","r")
# print(file.read())
# file.close()

with open("new.txt","a") as f:
    f.write("beiiiiii guyzzzz")
with open("new.txt","r") as f:
    print(f.read())