# This is a sample Python script.
import random
from operator import truediv
from selectors import SelectSelector


# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

# Oddball Prototype v1

def print_hi(name):
    # Use a breakpoint in the code line below to debug your script.
    print(f'Hi, {name}')  # Press Ctrl+F8 to toggle the breakpoint.


# Press the green button in the gutter to run the script.
if __name__ == '__main__':
    print_hi('PyCharm')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

import time
import sys
import math
import csv
import os
import random


hits = 0
misses = 0
false_alarms = 0
correct_rejections = 0

n_trials = 100

standard_probability = 0.90
oddball_probability = 0.10

red_circle = oddball_probability
blue_circle = standard_probability

def shuffle():
    oddball_prob = random.uniform(0.1,0.2)
    standard_prob = 1 - oddball_prob
    return oddball_prob, standard_prob

reaction_times = []
#----Generate Stimulus
for i in range(n_trials):
    x = random.random()
    if x < oddball_probability:
        stimulus = "red_circle"
        is_target = True
    else:
        stimulus = "blue_circle"
        is_target = False
    print(stimulus)

    # ----Generate Simulated Response
    if is_target:
        rt = random.uniform(0.2, 0.6)   # fast reaction
    else:
        rt = random.uniform(0.4, 0.9)   # slower reaction tendency
    reaction_times.append(rt)

    if is_target:
        response_probability = 0.80
    else:
        response_probability = 0.10

    response = "press" if random.random() < response_probability else "no_press"

#----Scoring
    if response == "press":
        if is_target:
            hits += 1
        else:
            false_alarms += 1

    else: # no press
        if is_target:
            misses += 1
        else:
            correct_rejections += 1

accuracy = (hits + correct_rejections) / n_trials

average_rt = sum(reaction_times) / len(reaction_times)

#results
print("\nRESULTS")
print("Hits:", hits)
print("Misses:", misses)
print("False alarms:", false_alarms)
print("Correct rejections:", correct_rejections)
print("Accuracy:", accuracy)
print("Average RT:", average_rt)













