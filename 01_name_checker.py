"""
Name Checker / Greeting Bot
----------------------------
Scans a string for the presence of a specific name ("Rakshit"). If the name
is NOT found inside the given string, the program greets the user with a
short scripted conversation.

Concepts demonstrated: functions, for loops, membership testing (`in`),
`time.sleep()` for pacing console output.
"""
import time

a = 'Rakshit'


def mlandai(num):  # mlandai stands for Machine Learning and AI.
    for i in num:
        print(i)
    if (a) not in num:
        print('Hi Master,\nHow are you?')
        input('')
        print('Have you become an AI and Machine Learning expert.')
        time.sleep(2)
        print("I know you have.")


num = 'MY NAME IS RAKSHIT'
mlandai(num)
