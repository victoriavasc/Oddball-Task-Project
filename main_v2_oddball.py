import time
import csv
import os
import random
from datetime import datetime
from scipy.stats import norm
from psychopy import visual, event, core


#EXPERIMENT PARAMETERS
hits = 0
misses = 0
false_alarms = 0
correct_rejections = 0

n_trials = 200
STIM_DURATION = 0.2  # PsychoPy uses seconds
ISI_DURATION = 0.9
RESPONSE_WINDOW = 1.0
ODDBALL_RATIO = 0.2   # 20% targets (or 0.1 if EEG-style)

SCREEN_W, SCREEN_H = 900, 650
FPS = 60
CIRCLE_R = 80

#COLORS
ODDBALL_C = (220,60,60)      # 10% press
DISTRACTOR_C = (255, 105, 180)  # 10% ignore
STANDARD_C = (60, 120, 220)

#TRIAL SEQUENCE
def build_trial_sequence(n: int, oddball_ratio: float) -> list:
        """
        Returns a shuffled list:
        True  = oddball (target)
        False = standard

        Constraint: no consecutive oddballs.
        """

        n_oddballs = round(n * oddball_ratio)
        n_standards = n - n_oddballs

        seq = [True] * n_oddballs + [False] * n_standards

        random.shuffle(seq)
        return seq

#NO TWO CONSECUTIVE ODDBALLS
        seq = [True] * n_oddballs + [False] * n_standards

        valid = False
        while not valid:
            random.shuffle(seq)
            valid = not any(seq[i] and seq[i+1] and seq[i+1]
                            for i in range(len(seq) - 1))


 #COMPUTE SIGNAL DETECTION MEASURE (D') FOR SENSITIVITY TO TARGETS
def d_prime(hits: int, misses: int, false_alarms: int, correct_rejections: int) -> float:
    """Signal detection theory sensitivity index d'."""

    n_signal = hits + misses
    n_noise = false_alarms + correct_rejections

    if n_signal == 0 or n_noise == 0:
        return float('nan')

    hit_rate = hits / n_signal
    false_alarm_rate = false_alarms / n_noise

    #prevent infinite z-scores (important for real data)
    hit_rate = min(max(hit_rate, 0.01), 0.99)
    false_alarm_rate = min(max(false_alarm_rate, 0.01), 0.99)

    return norm.ppf(hit_rate) - norm.ppf(false_alarm_rate)

# Create experiment window and clock
win = visual.Window(
    size=[800, 600],
    color="black",
    units="height"
)

clock = core.Clock()


# Screen 1: Text Instructions

title = visual.TextStim(
    win,
    text="Oddball Detection Test",
    pos=(0, 0.35),
    height=0.08,
    color="white",
    bold=True
)

instructions = visual.TextStim(
    win,
    text=(
        "You will see circles appearing one at a time.\n\n"
        "Most circles are BLUE (standard).\n"
        "Occasionally RED circles will appear (targets).\n"
        "Sometimes PINK circles will appear.\n\n"
        "Press SPACE as quickly as possible\n"
        "when you see a RED circle.\n\n"
        "Do NOT press SPACE for BLUE\n"
        "or PINK circles.\n\n"
        "Press SPACE to continue."
    ),
    pos=(0, -0.05),
    height=0.04,
    color="white",
    wrapWidth=0.90
)

title.draw()
instructions.draw()

win.flip()

# Wait here until participant presses SPACE
keys = event.waitKeys(keyList=["space", "escape"])

if "escape" in keys:
    core.quit()

# Clear keyboard events
event.clearEvents()

# Screen 2: Visual Examples

demo_title = visual.TextStim(
    win,
    text="Examples",
    pos=(0, 0.35),
    height=0.07,
    color="white",
    bold=True
)

# Standard (Blue)
standard_circle = visual.Circle(
    win,
    radius=0.05,
    fillColor="blue",
    lineColor="blue",
    pos=(-0.30, 0.00)
)

standard_label = visual.TextStim(
    win,
    text="Standard\n(No Press)",
    pos=(-0.30, -0.13),
    height=0.035,
    color="blue"
)

# Distractor (Pink)
distractor_circle = visual.Circle(
    win,
    radius=0.05,
    fillColor="pink",
    lineColor="pink",
    pos=(0.00, 0.00)
)

distractor_label = visual.TextStim(
    win,
    text="Distractor\n(No Press)",
    pos=(0.00, -0.13),
    height=0.035,
    color="pink"
)

# Target (Red)
target_circle = visual.Circle(
    win,
    radius=0.05,
    fillColor="red",
    lineColor="red",
    pos=(0.30, 0.00)
)

target_label = visual.TextStim(
    win,
    text="Target\n(Press SPACE)",
    pos=(0.30, -0.13),
    height=0.035,
    color="red"
)

begin_text = visual.TextStim(
    win,
    text=(
        "Be careful:\n"
        "PINK circles look similar to RED ones.\n\n"
        "Press ENTER to begin the experiment."
    ),
    pos=(0, -0.40),
    height=0.04,
    color=[0.9, 0.8, 0.3]
)

# Draw demo screen
demo_title.draw()

standard_circle.draw()
standard_label.draw()

distractor_circle.draw()
distractor_label.draw()

target_circle.draw()
target_label.draw()

begin_text.draw()

win.flip()

# Wait for ENTER before starting trials
keys = event.waitKeys(
    keyList=["return", "escape"]
)

if "escape" in keys:
    core.quit()

event.clearEvents()

# Fixation Cross Before Trials
fixation = visual.TextStim(
    win,
    text="+",
    height=0.08,
    color="white"
)

fixation.draw()
win.flip()
core.wait(0.5)

clock.reset()

# Ready for Phase 2 Trials

print("Begin oddball trials here.")


win.flip()

reaction_times = []
rt = clock.getTime()
if keys:
    reaction_times.append(rt)
    
#----Generate Stimulus
trial_sequence = build_trial_sequence(
    n_trials,
    ODDBALL_RATIO
)

for is_target in trial_sequence:
    # 1. Decide stimulus
    if is_target:
        stim = visual.Circle(
            win,
            radius=0.05,
            fillColor="red",
            lineColor="red"
        )
    else:
        stim = visual.Circle(
            win,
            radius=0.05,
            fillColor="blue",
            lineColor="blue"
        )

        # 2. Show stimulus
    stim.draw()
    win.flip()

    clock.reset()

    keys = event.waitKeys(maxWait=1.0, keyList=["space"])

    # 3. Score response
    if is_target and keys:
        hits += 1
    elif is_target and not keys:
        misses += 1
    elif not is_target and keys:
        false_alarms += 1
    else:
        correct_rejections += 1


total_scored = hits + misses + false_alarms + correct_rejections
accuracy = (hits + correct_rejections) / total_scored

average_rt = sum(reaction_times) / len(reaction_times)

# Reaction time
if len(reaction_times) > 0:
    average_rt = sum(reaction_times) / len(reaction_times)
else:
    average_rt = 0

#results
print("\nRESULTS")
print("Hits:", hits)
print("Misses:", misses)
print("False alarms:", false_alarms)
print("Correct rejections:", correct_rejections)
print("Accuracy:", accuracy)
print("Average RT:", average_rt)

