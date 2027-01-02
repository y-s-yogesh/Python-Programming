'''input() # input function in python is used to take the input or response from user & store the data into an named container called variable. 
eg: name = input("what's your name? ")
input() function --> pauses the program --> collects the response from user --> stores the data into an named container/variable --> by default the data type is text/string format.
Rule in python: Python can add string with string & numbers with numbers; not both at the same time.

Dynamic Messaging: when we want to glue many messages or the variables we use the concept of concatenation (+) where we glue up message to build the dynamic message.

eg: name = "yogesh"
    age = "24"
    print("Your name is " + name + " & your age is " + age)

Advance version of Dynamic messaging concatenation(+) function concept is f-string (formatted string).and
{} --> these are called as curly braces.
f-string is used to glue up messages & build dynamic messages.
eg: name = "yogesh"
    age = "24"
    print(f"Your name is {name} & your age is {age}")
# the variables are placed into curly braces to glue with message's & form dynamic message.

# Rule: the f-string has the ability to understand the data type in the curly braces & even perform additon to the age like {age + 1} & build up dynamic messages.

Methods / String tools in python:
.upper()    #name.upper()
.lower()    #name.lower()
.strip()    #name.strip()
.replace()  #name.replace("Yogesh", "Y S Yogesh")
len()       #len(name)

# Rule: Methods don't override the data, they just take copy of it & display it on the screen & incase of overriding we should do it manually by writing the addition line for overriding. eg: name = name.upper()

To add delay into the program: we use a library (time), which is imported at start & use the statement time.sleep(1) to add delay into the program.

eg: import time 
    time.sleep(1)
    print("The timer added to add delay into program.")

print("_" *20)  #prints 20 _ (_____________________)
print("^_^ " * 20)  # prints 20 happy faces
'''


'''
import time

print("Starting process...")

# Pause for 3 seconds
time.sleep(3)
print("3 seconds have passed.")

# Pause for half a second
time.sleep(0.5)
print("Done!")
'''

'''
import time

def countdown(seconds):
    while seconds > 0:
        print(f"Time remaining: {seconds}s ", end="\r")
        time.sleep(1)
        seconds -= 1
    print("Time's up!            ")

countdown(5)
'''

'''
import time

start_time = time.perf_counter()

# Code you want to time
time.sleep(2) 

end_time = time.perf_counter()
elapsed = end_time - start_time

print(f"Task finished in {elapsed:.2f} seconds.")
'''

'''
import threading

def alert():
    print("\nTimer finished!")

# Schedule alert() to run after 4 seconds without blocking
timer = threading.Timer(4.0, alert)
timer.start()

print("Timer started. The program can still run other tasks right now...")
'''

'''
import time

def type_print(text, char_delay=0.05, line_delay=1.0):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(char_delay)
    print()  # Moves to the next line when finished
    time.sleep(line_delay)  # Pauses before the next line starts

# Control the speed and line pause for each statement:
type_print("Initializing system...", char_delay=0.04, line_delay=1.5)
type_print("Loading assets...", char_delay=0.08, line_delay=0.5)
type_print("ACCESS GRANTED!", char_delay=0.02, line_delay=2.0)
'''

'''
import time

def word_print(text, word_delay=0.3, line_delay=1.0):
    for word in text.split():
        print(word, end=" ", flush=True)
        time.sleep(word_delay)
    print()
    time.sleep(line_delay)

word_print("Welcome to the main terminal.", word_delay=0.25, line_delay=1.0)
word_print("Choose your next move carefully.", word_delay=0.4, line_delay=0.5)
'''

'''
import time

# Sudden appearance
print("=== SYSTEM ALERT ===")
time.sleep(1)

# Typed sequence
type_print("Warning: Power levels dropping...", char_delay=0.05, line_delay=1.0)

# Sudden appearance
print("[CRITICAL ERROR]")
'''
