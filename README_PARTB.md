# Freenove 4WD Smart Car - Hybrid Tracker

Python code for autonomous line following with obstacle detection on the Freenove 4WD Smart Car.

## What it does

- Follows black lines using infrared sensors
- Stops when obstacles are detected (under 20cm)
- Buzzer sounds when obstacles found
- Auto-searches for line when lost

## How to run

```bash
python hybrid_tracker.py
```

## Requirements

- Freenove 4WD Smart Car kit
- Python with Freenove libraries

## Controls

The car automatically:
- Goes straight when line is centered
- Turns right when line is on left
- Turns left when line is on right  
- Searches when no line detected
- Stops and beeps for obstacles

Press Ctrl+C to stop.