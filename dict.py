student = {"name": "Hasna","age": 24,"place": "kerala"}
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
b = student.setdefault("mark", 32)
print(b)