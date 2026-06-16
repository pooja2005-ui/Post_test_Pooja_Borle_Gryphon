l = ['Bhopal','Betul','Pune','Mumbai','Nagpur','Delhi','Shimla','Indore']

print(f"First four cities are {l[:4]}")
print(f"Last four cities are {l[4:]}")

l.append("Panji")
print(f"new list is {l}")

l.pop(0)
print(f"after deletion list is {l}")

t = tuple(l)
print(f"converted list into tuple is {t}")