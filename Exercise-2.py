import tkinter as tk
import random

root = tk.Tk()
root.title("Alexa Joke Teller")
root.geometry("400x250")
root.config(bg="white")


with open("Advanced Prog Exercises//randomJokes.txt", "r") as file: #opens my files
    jokes = [line.strip() for line in file if line.strip()] #reads the lines in my file

def tell_joke():
    global setup, punchline
    joke = random.choice(jokes) #selects random joke lines
    if '?' in joke:
        setup, punchline = joke.split('?', 1) #checks if the joke has a ? then it will strip that line aka the punchline from the code
        joke_label.config(text=setup.strip() + '?')
        punchline_button.config(state='normal') #makes the show punchline button visible after the joke
    else:
        joke_label.config(text=joke)
        punchline_button.config(state='disabled') #in the menu while theres no joke yet it disables the show punchline

def show_punchline(): #Disables the show punchline button again after showing the punchline
    joke_label.config(text=punchline.strip())
    punchline_button.config(state='disabled')

def quit_app(): #destroys the gui
    root.destroy()

title_label = tk.Label(root, text="Alexa tell me a joke", font=("Arial", 16, "bold"), bg="white")
title_label.pack(pady=10)

joke_label = tk.Label(root, text="Click the button dude", wraplength=350, font=("Arial", 12), bg="white")
joke_label.pack(pady=20)

joke_button = tk.Button(root, text="Alexa tell me a joke", command=tell_joke, font=("Arial", 12))
joke_button.pack(pady=5)

punchline_button = tk.Button(root, text="Show Punchline", command=show_punchline, state='disabled', font=("Arial", 12))
punchline_button.pack(pady=5)

quit_button = tk.Button(root, text="Quit", command=quit_app, font=("Arial", 12))
quit_button.pack(pady=5)

root.mainloop()
