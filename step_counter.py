# Micro:bit Step Counter (MakeCode Python)
# Tip: Change goal from 5 to 100 for a bigger daily target!

steps = 0
goal = 5

basic.show_number(0)


# Shake to count 1 step
def on_gesture_shake():
    global steps
    steps += 1
    basic.show_number(steps)
    if steps == goal:
        basic.show_icon(IconNames.HAPPY)
        basic.show_string("GOAL!")
        basic.show_number(steps)


input.on_gesture(Gesture.SHAKE, on_gesture_shake)


# Button A: show total steps
def on_button_pressed_a():
    basic.show_number(steps)


input.on_button_pressed(Button.A, on_button_pressed_a)


# Button B: show estimated distance in meters (0.7m per step)
def on_button_pressed_b():
    meters = round(steps * 0.7)
    basic.show_number(meters)
    basic.show_string("M")


input.on_button_pressed(Button.B, on_button_pressed_b)


# Button A+B: reset counter to 0
def on_button_pressed_ab():
    global steps
    steps = 0
    basic.show_icon(IconNames.YES)
    basic.show_number(0)


input.on_button_pressed(Button.AB, on_button_pressed_ab)
