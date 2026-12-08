import random
import time

operations = {
    "+": lambda x, y: x + y,
    "-": lambda x, y: x - y,
    "*": lambda x, y: x * y,
}

min_operand = 3
max_operand = 20
total_problems = 10

def generate_problem():
    left = random.randint(min_operand, max_operand)
    right = random.randint(min_operand, max_operand)
    operator = random.choice(list(operations))

    expr = f"{left} {operator} {right}"
    answer = operations[operator](left, right)
    return expr, answer

input("Press enter to start!")
print("-"*40)

start_time = time.time()
correct_answers = 0
total_attempts = 0
for i in range(total_problems):
    expr, answer = generate_problem()
    while True:
        user_answer = input(f"\nProblem #{i+1}:     {expr} = ")
        try:
            user_answer = int(user_answer)
        except ValueError:
            print("Invalid input!")
            continue

        total_attempts += 1
        if user_answer == answer:
            print("Correct answer!")
            correct_answers += 1
            break
        else:
            print("Wrong answer!")

end_time = time.time()
total_time_taken = round((end_time - start_time), 2)

print()
print("-"*40)
print(f"Nice work! You finished in {total_time_taken} seconds!\n")
print(f"Accuracy: {(correct_answers/total_attempts)*100:.2f}%")