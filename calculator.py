 # Voice-Enabled Scientific Calculator Using Python and Speech Recognition
import pyttsx3
import math
from tkinter import *
from pygame import mixer
import speech_recognition
mixer.init()
engine = pyttsx3.init()

# Optional: adjust voice speed
engine.setProperty('rate', 170)
def speak(text):
    engine.say(str(text))
    engine.runAndWait()
def click(value):
    ex=entryfield.get()
    answer=""

  
    try:
   
      if value=="C":
          ex=ex[0:len(ex)-1]
          entryfield.delete(0, END)
          entryfield.insert(0, ex)
          return
      elif value=="CE":
          entryfield.delete(0, END)
      elif value=="√":
          answer=math.sqrt(float(eval(ex)))
          
      elif value=="π":
          answer=math.pi
      elif value=="cosθ":
          answer=math.cos(math.radians(eval(ex)))
      elif value=="tanθ":
          answer=math.tan(math.radians(eval(ex)))
      elif value=="sinθ":
          answer=math.sin(math.radians(eval(ex))) 
      elif value=="2π":
          answer=2*math.pi
      elif value=="cosh":
          answer=math.cosh(eval(ex))
      elif value=="tanh":
          answer=math.tanh(eval(ex))
      elif value=="sinh":
          answer=math.sinh(eval(ex))
      elif value==chr(8731):
          answer=eval(ex)**(1/3)  
      elif value=="x\u00B2":
          answer=eval(ex)**2
      elif value=="x\u02b8":
          entryfield.insert(END,"**")
          return
      elif value=="x\u00B3":
          answer=eval(ex)**3
      elif value=="ln":
          answer=math.log2(eval(ex))
      elif value=="deg":
          answer=math.degrees(eval(ex))
      elif value=="rad":
          answer=math.radians(eval(ex))
      elif value=="e":
          answer=math.e
      elif value=="log₁₀":
          answer=math.log10(eval(ex))
      elif value=="x!":
          answer=math.factorial(int(eval(ex)))
      elif value==chr(247):
          entryfield.insert(END,"/")
          return
      elif value=="=":
          answer=eval(ex)
      else:
          entryfield.insert(END,value)
          return
      
      entryfield.delete(0, END)
      entryfield.insert(0, answer)  
    except Exception as e:
       entryfield.delete(0, END)
       entryfield.insert(0, "Error")
       print(e)
def add(a,b):
    return a+b
def sub(a,b):
    return a-b  
def mul(a,b):
    return a*b    
def div(a,b):  
    return a/b
def power(a,b): 
    return a**b
def square_root(a):
    return math.sqrt(a)
def logarithm(a,base):
    return math.log(a,base)
def factorial(a):
    return math.factorial(a)
def sine(a):
    return math.sin(math.radians(a))
def cosine(a):
    return math.cos(math.radians(a))
def tangent(a):
    return math.tan(math.radians(a))
def hyperbolic_sine(a):
    return math.sinh(a)
def hyperbolic_cosine(a):
    return math.cosh(a)
def hyperbolic_tangent(a):
    return math.tanh(a)
def degrees(a):
    return math.degrees(a)
def radians(a):
    return math.radians(a)
def cube_root(a):
     return a**(1/3)
def square(a):
    return a**2
def cube(a):
    return a**3
def mod(a,b):
    return a%b 
def lcm(a,b):
    l=math.lcm(a,b)
    return l
def hcf(a,b):
    h=math.gcd(a,b)
    return h
operations={"ADD":add,"+":add,"SUM":add,"PLUS":add,"ADDITION":add,"SUBTRACT":sub,"-":sub,"MINUS":sub,"SUBTRACTION":sub,"PRODUCT":mul,"*":mul,"INTO":mul,"X":mul,"MULTIPLICATION":mul,"MULTIPLY":mul,"/":div,"DIVIDE":div,"DIV":div,"DIVISION":div,"MODULUS":mod,"REMAINDER":mod,"%":mod,"MOD":mod,"^":power,"POWER":power,"√":square_root,"ROOT":square_root,"FACTORIAL":factorial,"LCM":lcm,"HCF":hcf,}
def findNumbers(t):
    l=[]
    for num in t:
        try:
            l.append(float(num))
        except ValueError:
            pass
    return l
def audio():
    mixer.music.load("music.mp3")
    mixer.music.play()

    sr = speech_recognition.Recognizer()

    with speech_recognition.Microphone() as m:
        try:
            sr.adjust_for_ambient_noise(m, duration=0.2)

            voice = sr.listen(m)

            text = sr.recognize_google(voice)

            print("You Said:", text)

            mixer.music.load("music 1.mp3")
            mixer.music.play()

            text_list = text.split()

            for word in text_list:

                if word.upper() in operations.keys():

                    l = findNumbers(text_list)

                    operation = word.upper()


                    if operation in ["FACTORIAL", "√", "ROOT"]:

                        if len(l) >= 1:

                            result = operations[operation](int(l[0]))

                            entryfield.delete(0, END)
                            entryfield.insert(0, result)

                            speak(f"The answer is {result}")

                            return

                   
                    elif len(l) >= 2:

                        result = operations[operation](l[0], l[1])

                        entryfield.delete(0, END)
                        entryfield.insert(0, result)

                        speak(f"The answer is {result}")

                        return

        except Exception as e:
            print("Voice Error:", e)
    
root=Tk ()
root.title("Scientific Calculator")
root.geometry("575x455+940+15")
root.configure(bg="black")  
logoImage = PhotoImage(file="clipart3491721 (4).png")
logolable = Label(root, image=logoImage, bg="black")
logolable.grid(row=0, column=0,)
micImage = PhotoImage(file="r6rek93io5ie5do603vkqvk919 (1).png")
micbutton = Button(root, image=micImage, bg="black", activebackground="black", bd=0,command=audio)
micbutton.grid(row=0, column=7,)


entryfield=Entry(root, width=37, font=('arial', 15, 'bold'), bg="navyblue", fg="white",bd=10,relief=SUNKEN)
entryfield.grid(row=0, column=0,columnspan=8)
button_text_list = ["C", "CE", "√", "+", "π", "cosθ", "tanθ", "sinθ",
                    "1", "2", "3", "-", "2π", "cosh", "tanh", "sinh",
                    "4", "5", "6", "*", chr(8731), "x\u02B8", "x\u00B3", "x\u00B2",
                    "7", "8", "9", chr(247), "ln", "deg", "rad", "e",
                    "0", ".", "%", "=", "log₁₀", "(", ")", "x!"]
rowvalue=1
columnvalue=0
for i in button_text_list:

    button=Button(root, width=4, height=2, bd=2, relief=SUNKEN,text=i,bg="black", fg="white",font=('arial', 18, 'bold'), activebackground="blue", activeforeground="white",command=lambda button=i: click(button))
    button.grid(row=rowvalue, column=columnvalue, padx=1, pady=1)
    columnvalue+=1
    if columnvalue>7:
      rowvalue+=1
      columnvalue=0
        

root.mainloop()