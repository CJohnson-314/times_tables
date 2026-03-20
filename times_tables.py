from questions import questions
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
os.makedirs(users_dir, exist_ok=True)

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

full_results = []
# Ask the questions and record results
for question in questions:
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

# Append the session to the user's file (load into memory, append, write back)
try:
    if not os.path.exists(user_file) or os.path.getsize(user_file) == 0:
        with open(user_file, 'w') as f:
            json.dump([session], f, indent=4)
    else:
        with open(user_file, 'r') as f:
            data = json.load(f)
        if not isinstance(data, list):
            data = [data]
        data.append(session)
        with open(user_file, 'w') as f:
            json.dump(data, f, indent=4)
except Exception:
    # On any error, create a single-item sessions array
    with open(user_file, 'w') as f:
        json.dump([session], f, indent=4)

