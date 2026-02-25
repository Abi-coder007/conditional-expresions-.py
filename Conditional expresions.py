#         Conditional expresions

num = 6

a = 6
b = 6
age = 11
temperature = 20
user_roll = "admn"

print(  "possitive" if num > 0 else "negative")
result = "EVEN" if num%2 == 0 else "ODD"
max_value = a if a > b else b
min_value = a if a < b else b
status = "adult" if age >=18 else "child"
weather = "HOT" if temperature >= 50 else "COLD"
access_level = "IN" if user_roll == "admin" else "NO"
print(result)
print(max_value)
print(min_value)
print(status)
print(weather)
print(access_level)


'''
o/p
possitive
EVEN
6
6
child
COLD
NO
'''
