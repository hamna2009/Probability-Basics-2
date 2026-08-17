import random
from tkinter import *
from PIL import Image, ImageTk

die = [1,2,3,4,5,6]

prob_6 = (die.count(6))/len(die)

def get_6():
    number = random.choice(die)
    if number == 6:
       rolling = Label(screen, text="The game can be started")
    else:
        rolling = Label(screen, text="Roll Again.")
    rolling.pack(pady=5)

screen = Tk()
screen.title("Dice Rolling Probability")
screen.geometry("400x400")
screen.configure(bg="lightblue")

dice = Image.open("image.png")
dice = dice.resize((200, 200))
pic =  ImageTk.PhotoImage(dice)

picture = Label(screen, image=pic)
picture.pack()

text = Label(screen, text=("Probability of getting a 6 is " + str(prob_6)), font=("Arial", 14), fg="darkblue") 
text.pack(pady=10)

button = Button(screen, text="Get a 6", font=("Arial", 12), command=get_6)
button.pack()

screen.mainloop()