# Randomly select 20 questions for the quiz
import random

nbr_questions = 5
questions = []

for question in range(1, nbr_questions + 1):
    a = random.randrange(2, 20)
    b = random.randrange(2, 20)
    c = a * b

    questions.append([a, b, c])