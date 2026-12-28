// Micro:bit Step Counter (MakeCode JavaScript)
// Tip: Change goal from 5 to 100 for a bigger daily target!

let steps = 0
let goal = 5

basic.showNumber(0)

// Shake to count 1 step
input.onGesture(Gesture.Shake, function () {
    steps += 1
    basic.showNumber(steps)
    if (steps == goal) {
        basic.showIcon(IconNames.Happy)
        basic.showString("GOAL!")
        basic.showNumber(steps)
    }
})

// Button A: show total steps
input.onButtonPressed(Button.A, function () {
    basic.showNumber(steps)
})

// Button B: show estimated distance in meters (0.7m per step)
input.onButtonPressed(Button.B, function () {
    let meters = Math.round(steps * 0.7)
    basic.showNumber(meters)
    basic.showString("M")
})

// Button A+B: reset counter to 0
input.onButtonPressed(Button.AB, function () {
    steps = 0
    basic.showIcon(IconNames.Yes)
    basic.showNumber(0)
})
