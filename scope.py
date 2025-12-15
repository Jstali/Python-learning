#local scope 
"""def myfunc():
    x=300
    print(x)
myfunc()"""

# Function Inside Function
"""def myfunc():
    x=20
    def myfunc1():
        y=30
        print(x+y)
    myfunc1()
myfunc()"""

# Global Scope
# A variable created outside of a function is global and can be used by anyone:
"""x = 300
def myfunc():
  print(x)
myfunc()
print(x)
"""
#naming variables
#if use same variable inside and outside the function the variable inside the function will be considered as local variable
#  and the outside variable will be considered as global variable
"""x = 300
def myfunc():
  x = 200
  print(x)
myfunc()

print(x)"""

# Global Keyword
# If you need to create a global variable, but are stuck in the local scope, you can use the global keyword.
"""x = 300
def myfunc():
  global x
  x = 200
myfunc()

print(x)"""
 

