# Import quiz questions and answer options from the question_answer module
from question_answer import options_list, questions_list

# Define the welcome message displayed to the user at the start of the quiz
welcome_text = """
------------------------------------
Welcome to the General Knowledge Quiz!

You will be given 20 questions, and each question has 4 options.
Choose the correct answer carefully and try your best.

Rules:

Each question has only one correct answer.
Select the option you think is correct.
No skipping once the quiz starts.
Your final score will be shown at the end.
Marking System:
1. +1 mark for each correct answer
2. -1 mark for each wrong answer

Also if you mistake more than 3 times you will be removed from the game

Good luck and have fun!
------------------------------------
"""

# Print the welcome message to the user
print(welcome_text)

# Initialize score counter (starts at 0, +1 for correct, -1 for wrong)
score = 0

# Initialize mistake counter (quiz ends if mistakes exceed 3)
mistake = 0

# Loop through each question in the quiz
for i in range(len(questions_list)):
  # Get the current question from the questions list
  question = questions_list[i]
  print("\n",question)
  
  # Get the 4 options for the current question (first 4 elements; 5th element is the correct answer index)
  options = options_list[i]
  # Display options a, b, c, d
  print(f"1. {options[0]}       2. {options[1]}")
  print(f"3. {options[2]}       4. {options[3]}")
  print("Write the option number only (1-4)")
  
  # Get user's answer (1-4) and convert to index (0-3)
  user_input = int(input("Enter your answer: "))
  user_input = user_input - 1

  # Check if the user's answer matches the correct answer (stored at index 4 in options list)
  if user_input == options[4]:
    # Correct answer: increase score by 1
    print("Congratulation! You have choose right option")
    score = score + 1
  else:
    # Wrong answer: decrease score by 1 and increment mistake counter
    print("Alas! You have choose wrong option")
    score = score - 1
    mistake = mistake + 1

    # If user makes more than 3 mistakes, end the quiz immediately
    if mistake > 3:
      print("\nYou have exceeded the mistake limit. Quiz ended!")
      break

# Display the final results after the quiz ends
print("\n" + "="*40)
print("QUIZ COMPLETED")
print("="*40)
print(f"Your final score is: {score}")
print(f"Total mistakes: {mistake}")