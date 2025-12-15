# dictionaries

person = {
   "name" :  "rajlakshmi",
    "age" : 21 ,
    "fav_colr" :"maroon ",
    "fav_song" : "dooro dooro"
}


#functions
def greet():
    print("rajlakshmi")
    print("welcome to the coding ptython ")


#funtion with parameters

def say_hello(name):
    print("hello " + name)
    print("welcome to new journey ")

# function with return

def add_number( a, b ) :
    result = a + b
    return result

# list comherensio
square = [ i* 2 for i in range(10)]
print(square)