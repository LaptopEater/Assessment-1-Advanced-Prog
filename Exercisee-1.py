from tkinter import *
from random import randint, choice  #I used a random integer library and choice lets me pick random + or - signs for the quiz

root = Tk()
root.title("Math Quiz")
root.geometry("350x350")   #This section creates my main window
root.config(bg="lightblue")

score = 0
question = 0
difficulty = ""  #My variables to store values the users makes in the quiz, like difficulty scores tries and questions in the quiz
tries = 1

def clear():
    for w in root.winfo_children():  #By destroying the main window aka the math quiz difficulty window i can switch from the menu to the quiz
        w.destroy()

def menu(): #Displays my main menu window has the buttons like the start etc
    clear()
    Label(root, text="Math Quiz", font=("Arial", 16, "bold"), bg="lightblue").pack(pady=10)
    Button(root, text="Easy", width=15, command=lambda: start("easy")).pack(pady=5)
    Button(root, text="Medium", width=15, command=lambda: start("medium")).pack(pady=5)
    Button(root, text="Advanced", width=15, command=lambda: start("hard")).pack(pady=5)

def start(level): #so when  difficulty is chosen this function is called and resets the questions by resetting the score and count of the questions
    global difficulty, score, question
    difficulty = level
    score = 0
    question = 0
    next_question()

def get_number(): #The numbers are determined by the difficulty the user chose so i made a range for each difficulty that decides the numbers that show
    if difficulty == "easy":
        return randint(1, 9)
    elif difficulty == "medium":
        return randint(10, 99)
    else:
        return randint(1000, 9999)

def get_sign(): #This just lets me switch random symbols in the quiz
    return choice(['+', '-'])

def next_question(): #Adds to teh question count and resets the try counter per question and returns the final results
    global num1, num2, op, tries, question
    question += 1
    tries = 1

    if question > 10:
        results()
        return

    num1 = get_number()
    num2 = get_number()
    op = get_sign()
    show_problem()

def show_problem(): #This code helps me show the questions in the gui
    clear()
    Label(root, text=f"Question {question}/10", font=("Arial", 12, "bold"), bg="lightblue").pack(pady=5)
    Label(root, text=f"{num1} {op} {num2} =", font=("Arial", 18, "bold"), bg="lightblue").pack(pady=10)

    global ans_entry, msg #adds a text box for my entry and checks the user input in the text box
    ans_entry = Entry(root, font=("Arial", 14))
    ans_entry.pack(pady=10)
    Button(root, text="Submit", command=check).pack()
    msg = Label(root, text="", bg="lightblue", font=("Arial", 12))
    msg.pack(pady=10)

def check(): #for this part i used a check function
    global score, tries
    try:
        user = int(ans_entry.get())
    except:
        msg.config(text="Please enter a number.", fg="red")
        return

    correct = num1 + num2 if op == '+' else num1 - num2

    if user == correct:
        msg.config(text="Correct!", fg="green")
        if tries == 1:
            score += 10
        else:
            score += 5
        root.after(1000, next_question)
    else:
        if tries == 1:
            tries += 1
            msg.config(text="Wrong.", fg="red")
        else:
            msg.config(text=f"Wrong answer, The Correct is: {correct}", fg="orange")
            root.after(1500, next_question)

def results(): # Calculates the tally of the score and prints out the score
    clear()
    Label(root, text="Quiz Completed", font=("Arial", 18, "bold"), bg="lightblue").pack(pady=10)
    Label(root, text=f"Your Score: {score}/100", font=("Arial", 14), bg="lightblue").pack(pady=5)

    if score >= 90:
        grade = "A+"
    elif score >= 80:
        grade = "A"
    elif score >= 70:
        grade = "B"
    elif score >= 60:
        grade = "C"
    elif score >= 50:
        grade = "D"
    else:
        grade = "F"

    Label(root, text=f"Grade: {grade}", font=("Arial", 14, "bold"), bg="lightblue").pack(pady=10)
    Button(root, text="Play Again", command=menu).pack(pady=5)
    Button(root, text="Exit", command=root.destroy).pack(pady=5)

menu()
root.mainloop()
