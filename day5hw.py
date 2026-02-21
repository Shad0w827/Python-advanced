#Modify the program to include additional fields

# import json
# user_data = {
#     "name": input("Enter your name"),
#     "age":int(input("Enter your age")),
#     "hobbies": input("Enter your hobbies (comma-seperated: ").split(","),
#     "sport": input("Enter your favorite sport")

# }

# with open("preferences.json", "w") as file:
#     json.dump(user_data, file,indent=4)
    
# with open("preferences.json","r") as file:
#     loaded_data = json.load(file)
#     print("User Preferences:", loaded_data)

#Write a file that reads a json file and prints the data
import json
with open("preferences.json","r") as file:
    loaded_data = json.load(file)
    print(loaded_data)
