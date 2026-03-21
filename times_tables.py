from questions import generate_questions
import time
import os
import json
import datetime

# Functions to print colored text for results later
def green(text):
    print(f"\033[92m {text}\033[00m")
def red(text):
    print(f"\033[91m {text}\033[00m")

# Get list of existing users
users_dir = os.path.join(os.path.dirname(__file__), 'users')
existing_users = [f[:-5] for f in os.listdir(users_dir) if f.endswith('.json')]
existing_users.sort()

print("Select a user or create a new one:")
for i, user in enumerate(existing_users, 1):
    print(f"{i}. {user}")
print(f"{len(existing_users) + 1}. Create new user")

choice = input("Enter your choice: ")

if int(choice) == len(existing_users) + 1:
    new_user = input("Enter new username: ")
    user_file = os.path.join(users_dir, f"{new_user}.json")
    with open(user_file, 'w') as f:
        json.dump([], f)
    current_user = new_user
else:
    current_user = existing_users[int(choice) - 1]

user_file = os.path.join(users_dir, f"{current_user}.json")
print(f"Using profile: {current_user}\n")
print("Enter the number of questions in the quiz \nOr enter 'stats' to see your user stats")

setup = input("Enter your choice: ")
if setup == 'stats':
    with open(user_file, 'r') as f:
        data = f.read()
    parsed_data = json.loads(data)
    total = sum(r['total'] for r in parsed_data if r['total'])
    score = sum(r['score'] for r in parsed_data if r["score"])
    total_time = sum(r['total_time'] for r in parsed_data if r['total_time'])
    print(f"Total questions: {total}")
    print(f"Correct answers: {score}")
    print(f"Percentage correct: {round(score / total * 100, 2)}%")
    print(f"Total time spent playing: {datetime.timedelta(seconds=total_time)}")


else:
    full_results = []
# Ask the questions and record results
    for question in generate_questions(int(setup)):
        start = time.time()
        print(str(question[0]) + ' x ' + str(question[1]))
        x = input()
        answer = question[2]
        if int(x) == answer:
            green(answer)
        else:
            red(answer)
        end = time.time()

        data = dict()
        data['question'] = str(question[0]) + ' x ' + str(question[1])
        data['answer'] = question[2]
        data['correct'] = int(x) == answer
        data['time_taken'] = end - start
        full_results.append(data)
        
# Show some stats to the user
    total = len(full_results)
    score = sum(1 for r in full_results if r["correct"])
    total_time = sum(r['time_taken'] for r in full_results if r['time_taken'])
    average_time = total_time / total
    print(f"Score: {score}/{total}")
    print(f"Total time taken: {total_time}")
    print(f"Average time per question {average_time}")

# Create a new session entry
    session = {
        'date': str(datetime.datetime.now()),
        'score': score,
        'total': total,
        'total_time': total_time,
        'average_time': average_time
    }

# Append the session to the user's file
    with open(user_file, 'r') as f:
        data = json.load(f)
    data.append(session)
    with open(user_file, 'w') as f:
        json.dump(data, f, indent=4)
