# using + operator to combine two strings
# give a gap before the double quotes then it will give a gap in the output
'''
a = "Luffy "
b = "is the captain of the Straw Hat Pirates."
print(a+b)
'''
# Create a variable outside of a function, and use it inside the function
'''
a = "one piece"
def myfunc():
    print("My favorite anime is " + a)
myfunc()
'''

# If you create a variable with the same name inside a function, this variable will be local, and can only be used inside the function.
# The global variable with the same name will remain as it was, global and with the original value.
# Create a variable inside a function, with the same name as the global variable
'''a = "one piece"
def myfunc():
    print("My favorite anime is " + a)
myfunc()
print("my favorite anime is " + a)'''

# use the global keyword if you want to change a global variable inside a function.
# To change the value of a global variable inside a function, refer to the variable by using the global keyword:
'''x = "awesome"
def myfunc():
  
  global x
  x = "fantastic"
myfunc()

print("one piece is " + x)
'''


