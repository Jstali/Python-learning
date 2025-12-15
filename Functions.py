# using arguments in function
""" def my_function(fname, lname):
  print(fname + " " + lname)

my_function("Emil", "Refsnes") """

#default argument value
"""def my_function(name="friend"):
  print("Hello", name)


my_function("Emil")
my_function("Tobias")
my_function()
my_function("Linus")"""

#function with one argument 
"""def one_piece(captan,crew):
    print(captan +" "+ crew)
one_piece("Luffy","is the capatan of strawhats")"""         #inga first argument ah fuction ku ulla call panananum aprm second argument ah call pananum autha last la function ulla namaku enna venumo atha print pananum

#default argument value
#inga vanthu arugument ku oru default value kuduthirukom aprm function ku call panumbodhu athuku value illana athu default value ah edukkum
"""def my_function(country="Norway"):
  print("I am from", country)
my_function("Sweden")
my_function("India")
my_function()
my_function("Brazil")
"""

"""def one_piece(favorite,name):
    print("my" , favorite ,"captain is",name)
one_piece(favorite="favorite one piece" , name="luffy") """   


#arbitrary arguments
"""def my_function(*captan):
    print("my favorite captain is "+ captan[0])
my_function("Gol D roger", "Shanks", "Luffy", "Kid", "Trafalgar D water law")  """  

#arbitrary arguments with more values
"""def my_function(*args):
    print("the first crewmate is ",args[0])
    print("the second crewmate is ", args[1])
    print("the third crewmate is ",args[2])
    print("the fourth crewmate is ",args[3])
    print("the fifth crewmate is ",args[4])
    print ("the sixth crewmate is ",args[5])
    print("the seventh crewmate is ",args[6])
    print("the eighth crewmate is ",args[7])
    print("the ninth crewmate is ",args[8])
    print("all the crew members are in the ship",args)"""

my_function("zoro","nami","usopp","sanji","chopper","nico robin","franky","brook","jimbei")   


#using *args with regular arguments
"""def my_function(greetings,*names):
    for name in names:
      print (greetings,name)
my_function("hello","zoro","sanji","loki")    """

# **kwargs
"""def describe_person(**details):
    print(details) 
describe_person(name="Luffy", age=19, role="Captain") """     #inga ithu vanthy dictionary values ahh print panuthu athoda key um sethu


# local scope
# a variable created inside the function are called local scope
"""def my_func():
    x = 300
    print(x)
my_func()    """

# Function Inside Function
"""def my_func():
    x = 120
    def inner_func():
        print(x)
    inner_func()
my_func()  """   

# Global Scope
# A variable created in the main body of the Python code is a global variable and belongs to the global scope.
# Global variables are available from within any scope, global and local.
"""x = 300
def my_func():
    print(x)
my_func()          #outside of the function la variable aah create pani aatha function ku ulladi call pani prinit panurom aathu thaan global scope 
print(x)"""

# Naming Variables
# ippo rendu variable create panurom orey name la onu vanthu veliya innu onu vanthu func ulladi appo athu vanthu rendu seperate variable aah convert aagum veliya irukurathu global nu ulladi irukurathu local nu 
"""x = "luffy"
def my_func():
    x = "zoro"
    print(x)
my_func()
print(x)    """

# Global Keyword
# global nu intha keyword aah use panna antha var ahh ella edathulaum use panalam
"""def myfunc():
  global x
  x = 300
myfunc()
print(x)"""

# To change the value of a global variable inside a function, refer to the variable by using the global keyword:
"""x = 300


def myfunc():
  global x
  x = 200


myfunc()

print(x)"""
