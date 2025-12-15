games = ["hockey " , "football" , "tennis " , " badminton " ]
print(games)
games.append("roblox")
print(games)

games.insert(2, "pokemon")
print(games)

games.remove("football")

print(games)

games.sort()
print(games)

print("you have "  + str(len(games)) +  " games ")

if "badminton" in games :
    print("hockey is in your collection")

else :
    print("hockey is not in your collection ")