print("=== Create Your Character ===")

name = input("What's your character's name? ")
age = input("How old are they? ")
power = input("What's their superpower? ")

character = {
    "name": name,
    "age": age,
    "power": power,
    "level": 1
}

print("\n🌟 Character Created! 🌟")
print("Name: " + character["name"])
print("Age: " + character["age"])
print("Power: " + character["power"])
print("Level: " + str(character["level"]))
print("\nYour adventure begins!")