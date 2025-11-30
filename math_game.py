from random import randint, choice
import threading

user_answers = [] # Lists for storing program and user responses
correct_answers = []


def time_game(prompt, timeout): # Asks the user for an answer within a time limit and returns it
    """
    Asks the user for an answer with a time limit and returns it.

    Parameters:
    prompt (str): The message displayed to the user.
    timeout (int): The time limit in seconds for answering.

    Returns:
    str or None: The user's input if answered in time, otherwise None.
    """
    print(prompt)
    result = None

    def get_input():
        nonlocal result
        result = input("Your answer: ")
    
    input_thread = threading.Thread(target=get_input)
    input_thread.start()
    input_thread.join(timeout)
    if result is None:
        print("\nTime out! Please press Enter to continue")
        input_thread.join()
        return None
    
    return result

def solve_task(x, y, i): # Output of tasks by the selected operator
    """
    Generates a math problem with the selected operator and records the user's answer.

    Parameters:
    x (int): The first number in the task.
    y (int): The second number in the task.
    i (int): The number of the current task (used for display).

    Behavior:
    - Chooses the correct operation based on the global 'operator' variable.
    - If operator is '&', randomly chooses between '+' and '*'.
    - Prompts the user for an answer, optionally with a time limit.
    - Stores the correct answer in 'correct_answers' and the user's answer in 'user_answers'.

    Returns:
    bool: Always returns True to indicate the task was processed.
    """
    if operator == '&':
        random_operator = choice(('+', '*'))
        if random_operator == '+': answer = x + y
        elif random_operator == '*': answer = x * y
    elif operator == '+': answer = x + y
    elif operator == '*': answer = x * y
    elif operator == '-': answer = x - y
    elif operator == '/': answer = x / y
    else:
        raise ValueError(f"Error: incorrect operator {operator}")
    correct_answers.append(answer)   

    try:
        if time == 'y':
            prompt = f"{i}) {x} {operator if operator != '&' else random_operator} {y}"
            user_answer = time_game(prompt, 5) # Getting a user response with a timer
            if user_answer is None:
                user_answers.append(None)
            else:
                try:
                    user_answers.append(int(user_answer))
                except ValueError:
                    user_answers.append(None)
        elif time == 'n':
            user_answer = int(input(f"{i}) {x} {operator if operator != '&' else random_operator} {y} = "))
            user_answers.append(user_answer)
    except ValueError:
        print("Error: You should enter only integer num!")
        user_answers.append(None)
    return True


def random_nums(task, num_size): # A function that generates random numbers from a given range and their quantity
    """
    Generates random numbers for a series of math problems and processes each task.

    Parameters:
    task (int): The number of tasks/problems to generate.
    num_size (int): The size/range of numbers chosen by the user (1, 2, or 3).
    
    Behavior:
    - For each task, generates two random numbers within the selected range.
    - If the operator is division, ensures the numbers divide evenly.
    - Calls 'solve_task' for each pair of numbers.
    - After all tasks, calls 'scoring' to calculate and display results.

    Returns:
    bool: Always returns True after scoring is complete.
    """
    if operator == '/': # Separate iteration for the division operator
        for i in range(1, task + 1):
            while True:
                if num_size == 1: x, y = randint(10, 100), randint(10, 100)
                elif num_size == 2: x, y = randint(10, 500), randint(10, 500)
                else:
                    x , y = randint(10, 1000), randint(10, 1000)
                if x % y == 0: break # Checking whether a number is divisible evenly for easy problem solving
                else:
                    continue
            solve_task(x, y, i)
    else: # Iteration for all other operators
        for i in range(1, task + 1):
            if num_size == 1: x, y = randint(10, 100), randint(10, 100)
            elif num_size == 2: x, y = randint(10, 500), randint(10, 500)
            else:
                x , y = randint(10, 1000), randint(10, 1000)
            solve_task(x, y, i)
                
    return scoring(user_answers, correct_answers)

 
def main(): # The main function in which the selection of values ​​occurs
    """
    Prompts the user to select all necessary options for the math game 
    (operator, number of tasks, number size, and whether to use a timer).

    Parameters: 
    None

    Returns:
    bool: Always returns True after generating and processing all tasks.
    """
    while True:
        print("\nOperators: +, *, -, / (if you want use + and * together input &)")
        try:
            global operator # Use a global variable for the selected operator
            operator = input("Your choice: ")
            if operator not in ('+', '-', '*', '/', '&'): raise ValueError()

            task = int(input("How many tasks you want to solve (5-50): "))
            if not 5 <= task <= 50: raise ValueError() 

            num_size = int(input("What number size you want (1: 10-100, 2: 10-500, 3: 10-1000)\nYour choice: "))
            if num_size not in (1, 2, 3): raise ValueError()
            
            global time
            time = input("You want to have 5 seconds to solve the task (y/n): ")
            if time not in ('y', 'n'): raise ValueError()
            print('\n--------------Start!--------------\n')
            break
        except ValueError:
            print("\nError: You entered an incorrect value from the suggested ones!") 
    
    return random_nums(task, num_size)


def scoring(user_list, correct_list): # Подсчет и вывод ответов 
    """
    Calculates and displays the percentage of correct answers 
    and shows a comparison between the user's answers and the correct answers.

    Parameters:
    user_list (list): User's responses to the tasks.
    correct_list (list): Correct answers generated by the program.

    Returns:
    bool: Always returns True after calculating and displaying the results.
    """
    count = 0
    for user, program in zip(user_list, correct_list):
        if user == program:
            count += 1
    correct_answer_percentage = count / len(correct_list) * 100
    print(f"\nCorrect answers in percentage: {correct_answer_percentage}%\n- Your answers {user_list}\n- Correct answers{correct_list}")
    return True

if __name__ == "__main__": main()