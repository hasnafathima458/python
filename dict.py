# student = {"name": "Hasna","age": 24,"place": "kerala"}
# print(student)
# print(student["age"])

# a = student.get("place")  //can use get
# print(a)

# print(student.keys())

# x = student.keys()
# print(x)
# student["div"] = "b"
# print(x)

# print(student.values())

# print(student.items())

# student["age"] = 12
# print(student)

# student.update({"place": "mz"})
# print(student)

# student["div"] = "c"
# print(student)

# student.pop("age")
# print(student)

# student.popitem()
# print(student)

# del student["name"]
# print(student)

# student.clear()
# print(student)

# b = student.copy()
# print(student)
# print(b)

# b = dict(student)
# print(student)
# print(b)

# student = {
#     "std1":{"name": "Hasna","age": 24,"place": "kerala"},
# "std2":{"name":"sinu","age":23,"place":"mal"},
# "std3":{"name":"sid","age":25,"place":"mac"}
# }
# print(student)

# student.setdefault("mark", 32)
# print(student)
# b = student.setdefault("age", 23)
# print(b)
# b = student.setdefault("mark", 32)
# print(b)

# numbers=[1,2,3,4,5]
# square={}
# for n in numbers:
#     square[n]=n*n
# print(square)   
#     // using dict comprehension
# numbers=[1,2,3,4,5]
# square={n:n*n for n in numbers}
# print(square)


# std={"class": 9,"age": 10, "mark": 44}
# even={key: value for key,value in std.items() if value % 2 == 0}
# print(even)

# a={"a":1,"b":"abc","c":"rd","d":2.4}
# keys=[]
# for key,value in a.items():
#     if not isinstance(value,str):
#         keys.append(key)
# for key in keys:
#     del a[key]  
# print(a)          

# a={"c":1,"d":34,"e":7,"f":10,"g":13}
# odd={}
# for key,value in a.items():
#     if value % 2 != 0:
#         odd={key:value}
#         print(odd)

# numbers=[-3,-1,0,2,5]
# result={}
# for x in numbers:
#     if x > 0:
#         result[x]="positive"
#     else:
#         result[x]="negative"
# print(result)   

# numbers=[-3,-1,0,1,2,5]
# d={i:"positive" if i > 0 else("negative" if i < 0 else "zero")for i in numbers}
# print(d)

# numbers={n: n**3 for n in range(1,6)}
# print(numbers)

names=["appe","banan","orage"]
result={n: len(n) for n in names}
print(result)