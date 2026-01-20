# Importing time module to generate a dynamic number based on current time
import time
print("....Guess the number....")
print("I am thinking of a number between 1 and 20")
secret_number=int(time.time())%20+1
attempts=0
# Guessing loop: keep guessing until correct
while True:
    user_input=input("Enter your guess :")
    # Validate input – check if it contains only digits
    if not user_input.isdigit():
        print("Invalid Input.Please enter a number only! :")
        continue
    guess=int(user_input)
    attempts+=1
    if guess ==secret_number:
        print(f"Congratulations!You have guessed the number")
        break
    elif guess < secret_number:
        print("Please enter a higher number! Try again")
    else:
        print("Please enter a lower number! Try again")
# Message after game ends
print("\nThanks for playing! Hope you enjoyed the game.")


print("....Word scramble game....")
words = ['python', 'javascript', 'java','automation', 'pytest', 'guvi', 'selenium']

# Select a different word each run based on current time
index = int(time.time()) % len(words)
selected_word = words[index]
scrambled_word = ""
# Scramble by swapping every two adjacent letters
for i in range(0, len(selected_word), 2):
    if i + 1 < len(selected_word):
        scrambled_word += selected_word[i + 1] + selected_word[i]
    else:
        scrambled_word += selected_word[i]
print("Scrambled word  :", scrambled_word)
# Guessing loop: keep guessing until correct
while True:
    guess = input("Guess the word: ").strip().lower()
    if guess == selected_word.lower():
        print("Congratulations! You guessed it right.",)
        break
    else:
        print("Wrong guess.Please Try again.")
# Message after game ends
print("\nThanks for playing! Hope you enjoyed the game.")