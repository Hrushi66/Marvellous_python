a = 10  
b = 10
c = [10]
d = [10]
print(id(a)==id(b))
print("id of variable a", id(a))
print("id of variable b", id(b))
print("id of variable c", id(c))
print("id of variable d", id(d))

# id of variale a and b will be same because both are pointing to same object in memory.
# id of variable c and d will be different because both are pointing to different objects in memory.