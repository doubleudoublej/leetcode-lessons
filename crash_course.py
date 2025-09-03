# Leetcode Crash Course 04092025
# Prepared for dEEEvelopers
# by WONG JIA JUN VP Ops


# Variables 
x = 'Hello World'
y = 5
print("x:",x)
print("y:",y)

print("-----")

# Lists
my_list = [1,2,3,4,5]
print("Numbers:", my_list)
print("First element:", my_list[0])
print("Last element:", my_list[-1])

print("-----")

# Booleans
is_even = (y % 2 == 0) 
# Modulus operator ^^ -- % --
# checking if there is any remainder when divided by 2
print("Is y even?", is_even)

print("-----")

# If statements
if y > 10:
    print("y is greater than 10")
elif y == 5:
    print("y is equal to 5")
else:
    print("y is less than 10 and not equal to 5")

print("-----")

# Loops
numbers = [10,20,30,40,50]
for n in numbers:
    print("I found", n)

count = 0
while count < 3:
    print("While loop count:", count)
    count += 1

print("-----")

# Functions
def add(a, b):
    return a + b

result = add(3,7)
print("Sum of 3 and 7 is:", result)


print("-----")

# Range
for i in range(3):
    print("Range value:", i)


print("-----")

# Strings
s = "Hello World"
print("String value:", s)
print("String length:", len(s))
print("String uppercase:", s.upper())
print("First character:", s[0])
print("Substring (0-6):", s[0:7])


print("-----")

# Dictionaries

alice = {"name": "Alice", "age": 20}
bob = {"name": "Bob", "age": 22}

print("Person 1:", alice)
print("Person 2:", bob)
print("Person 1 name:", alice["name"])
print("Person 2 age:", bob["age"])

print("-----")
