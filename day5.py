# Json (Java script object notation)

# -> lightweight data format used to exchange information between systems.

# -> commonly used in API's (application programming interface)

# Example:

# {
#     "name" : "Paarth"

#     "age" : 12

#     "hobbies"  : ["coding","running"]

# }

# import json
# data = {
#     "name": "Alice",
#     "age": 30,
#     "hobbies": ["drawing", "coding"]
# }
# with open("data.json", "w") as file:
#     json.dump(data, file)

# with open("data.json", "r") as file:
#     loaded_data = json.load(file)
#     print(loaded_data)


import json
# Collect user data
user_data = {
    "name": input("Enter your name: "),
    "age": int(input("Enter your age: ")),
    "hobbies": input("Enter your hobbies (comma-separated): ").split(",")
}
# Save to JSON file
with open("preferences.json", "w") as file:
    json.dump(user_data, file,indent=4)
# Load and display data
with open("preferences.json", "r") as file:
    loaded_data = json.load(file)
    print("User Preferences:", loaded_data)
