count = 1

while count <= 5:
    print(" count is " + str(count))
    count = count +1


print("done counting ")

energy = 5

while energy >0 :
    print("you have " + str(energy)+ "energy left to win " )
    energy = energy -3


print("you are tired time to reset ")

# boolean

is_sunny = True
is_raining = False

if is_sunny :
    print("lets bath , its fun ")

if is_raining:
    print("lets dance , its your fav rain ")
else :
    print("perfect day to go outside ")

 # comparision operator
age = 12
height = 150

if age > 10 :
    print("you're more than 10 year ")

if height >=150:
    print("you are tall enough to fight ")

fav = "momo"
if fav == "momo" :
    print("momo is tasty")

weather = " sunny "
if weather !="rainy":
    print("dont take umbrella")


 # string magic

name = "python"
print(name.upper())
print(name.lower())
print(len(name))

first_name = "marry "
second_name ="john "
full_name = first_name + " " + second_name
print(full_name)


# Dictionaries
my_pet = {
    "name" : "jacky" ,
    "type" : "dog" ,
    "colour" : "white" ,
    "age": 15 ,
}
print(my_pet["name"])
print("My pet is a " + my_pet["colour"] + " " + my_pet["type"])


