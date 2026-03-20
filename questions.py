# Randomly select 20 questions for the quiz
import random
def generate_questions(nbr_questions: int) -> list:
    questions_list = []
    for question in range(1, nbr_questions + 1):
        a = random.randrange(2, 20)
        b = random.randrange(2, 20)
        c = a * b

        questions_list.append([a, b, c])
    return questions_list
