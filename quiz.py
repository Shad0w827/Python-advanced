import random
questions =  [
    {
        "question":"What is the capital of Nepal?",
        "options": ["Pokhara","Delhi","Kathmandu","Washington D.C"],
        "answer":"c"
    },
    {
        "question":"What is 13 to the power of 4",
        "options": ["44145","28561","39451","42061"],
        "answer":"b"
    },

    {
        "question":"What word does this description match. Kinda and generous",
        "options": ["Acclaim","Seize","Benevelonent","abstain"],
        "answer":"c"
    },

    {
        "question":"When did ww2 start",
        "options": ["1939","1942","1937","1940"],
        "answer":"a"
    },

    {
        "question":"Whats the fastest land animal on the planet",
        "options": ["zebra","pronghorn","cheetah","horse"],
        "answer":"c"
    },

    {
        "question":"How many stripes are on the us flag?",
        "options": ["17","12","10","13"],
        "answer":"d"
    },


    {
        "question":"What are the three main layers of the earth",
        "options": ["Crust,Shell,Layer","Crust,Mantle,Core","Co2,H20,02","meteor,AU,Core"],
        "answer":"b"
    },

    {
        "question":"When did USA get it's independence",
        "options": ["1776","1649","1750","1789"],
        "answer":"a"
    },


    {
        "question":"What is the only food that never spoil",
        "options": ["Sugar","Honey","Salt","Tumeric"],
        "answer":"b"
    },


    {
        "question":"Which country is the great barrier reef in?",
        "options": ["Australia","Brazil","USA","France"],
        "answer":"a"
    },
]


random.shuffle(questions)
score = 0
letters = ["a","b","c","d"]
print("Welcome to quiz game")
print("-----------------------------------------------------------------")
for i in range (10):
    q = questions[i]
    print(f"\n{i + 1}.{q["question"]}")
    print("a)", q["options"][0])
    print("b)", q["options"][1])
    print("c)", q["options"][2])
    print("d)", q["options"][3])
    useranswer = input("Choose : A, B, C, or D ").lower()
    if useranswer == q["answer"]:
        print("correct answer")
        score = score + 1
    else:
        correctoption = q["answer"]
        correcttext = q["options"][letters.index(correctoption)]
        print(f"wrong answer, the correct answer is {correctoption}){correcttext}")
print("\n quiz completed!")
print(f"Your score is {score}/10")
