# micro:bit Step Counter

A simple step counter built with **Microsoft MakeCode** for a 6th-grade school project.

## How it works
- **Shake** → adds **1 step** (shows a smiley face and `"GOAL!"` when you reach your goal)
- **Button A** → shows total **steps**
- **Button B** → shows estimated **distance** in meters (`steps × 0.7`)
- **Button A + B** → **resets** the counter back to `0`

> Note: `goal` is set to `5` for quick testing. Change it to `100` (or any number you want) for a bigger challenge.

## Files
- `main.ts` — MakeCode JavaScript code (auto-converts to Blocks in MakeCode)
- `step_counter.py` — MakeCode Python version

## How to run it
1. Open [makecode.microbit.org](https://makecode.microbit.org) and click **New Project**.
2. Switch to the **JavaScript** tab (or **Python** tab).
3. Paste the code from `main.ts` (or `step_counter.py`).
4. Click **SHAKE**, **A**, **B**, and **A+B** on the simulator on the left.
5. *(Optional)* Plug in a real micro:bit, click **Download**, and drag the `.hex` file onto the `MICROBIT` drive.
