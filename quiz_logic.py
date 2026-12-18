# Quiz Logic:

import random

# The question table: each question is one row, written as a dictionary
QUESTIONS = [
    {
        "question": "Which gas is the largest long-term contributor to human-caused warming?",
        "answers": ["carbon dioxide", "co2"],
        "explanation": "Burning fossil fuels releases CO2, which stays in the air for centuries.",
    },
    {
        "question": "What is the name of the 2015 international climate agreement? (Hint: named after a city)",
        "answers": ["paris agreement", "paris"],
        "explanation": "The Paris Agreement was adopted in 2015 and aims to limit warming well below 2 degrees.",
    },
    {
        "question": "What is the stretch temperature goal in the Paris Agreement, in degrees Celsius?",
        "answers": ["1.5", "1.5c", "1.5°c", "1.5 c"],
        "explanation": "The agreement pursues efforts to limit warming to 1.5 degrees above pre-industrial levels.",
    },
    {
        "question": "Which gas traps heat and is released by livestock and rice paddies?",
        "answers": ["methane", "ch4", "methan"],
        "explanation": "Methane is a potent greenhouse gas that also leaks from oil and gas systems.",
    },
    {
        "question": "What is the most common gas in Earth's air?",
        "answers": ["nitrogen", "n2"],
        "explanation": "Nitrogen makes up about 78 percent of the air we breathe.",
    },
    {
        "question": "About what percent of the air is oxygen?",
        "answers": ["21", "21%", "21 percent"],
        "explanation": "Oxygen makes up about 21 percent of the air.",
    },
    {
        "question": "Which gas makes up about 1 percent of the air?",
        "answers": ["argon", "ar"],
        "explanation": "Argon makes up about 0.9 percent of dry air.",
    },
    {  
        "question": "What are the five main layers of the atmosphere from the ground up?",
        "answers": ["troposphere, stratosphere, mesosphere, thermosphere, and exosphere", 
                    "troposphere, stratosphere, mesosphere, thermosphere, exosphere", 
                    "troposphere stratosphere mesosphere thermosphere exosphere"],
        "explanation": """There are 5 atmosphere layers from the ground to space which are troposphere (0m - ~12km)
          ,stratosphere (~12km - ~50km)
          , mesosphere (~50km - ~80km)
          , thermosphere (~80km - ~700km)
          , and exosphere (~700km - ~10.000km).""",
    },
]

def pick_questions(amount):
    return random.sample(QUESTIONS, amount)


def display_answer(question):
    return question["answers"][0]


def check_answer(question, user_text):
    accepted = [answer.lower() for answer in question["answers"]]
    return user_text.strip().lower() in accepted
