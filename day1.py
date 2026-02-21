#function
#def greet(name):
#  return f"Hello {name}"

#print(greet(Paarth))

#Loop
#for loop --> if range is fixed
# while loop ----> conditions

#numbers = [1,2,3]
#for num in numbers:
#    print(num)

#Data structure
#List ---> multiple values stored on a single variable
#Dictionary ---->  multiple values stored on a single variable with key value pairs.

dict = {"Harry Potter":"Jk Rollin","Song of Ice and Fire":"GRR Martin"}
#name = ["Utsav","Paarth","Merocodingclass","Python"]
#print(dict)
#print(name)

for title,author in dict.items():
    print(f"The book {title} is written by {author}")\
    
scores = {
    "Alice":85,
    "Bob":90,
    "Charlie":78,
    "Diana":92,
    "Eve":88
}
def calculate_total_and_average(score_dict):
    total = 0
    for score in score_dict.values():
        total =total + score 
    average = total / 5
    return total, average

total_score,average_score = calculate_total_and_average(scores)
print(f"Total score: {total_score}")
print(f"Average: {average_score}")