# U.S. States Guessing Game

An interactive Python quiz game built with `turtle` and `pandas` where players try to name all 50 U.S. states. Correct guesses are written directly onto the map at their geographic locations.

## Features

- Interactive U.S. map using Turtle graphics
- Guess all 50 states
- Tracks correct answers
- Prevents duplicate guesses
- Case-insensitive input handling
- Writes guessed states on the map
- Saves guessed states to a CSV file when exiting early

## Technologies Used

- Python
- Turtle
- Pandas

## Project Structure

```bash
project/
│
├── main.py
├── 50_states.csv
├── blank_states_img.gif
└── guessed_states.csv   # generated when exiting
```

## How It Works

1. A blank U.S. map loads as the game background.
2. Player enters state names in a popup prompt.
3. If correct:
   - State is added to guessed list
   - Coordinates are pulled from `50_states.csv`
   - State name is written on the map
4. Game continues until:
   - All 50 states are guessed
   - Player types `Exit`

When `Exit` is entered, guessed states are saved into:

```bash
guessed_states.csv
```

## CSV Data Format

`50_states.csv`

```csv
state,x,y
Alabama,139,-77
Alaska,-204,-170
...
```

- `state` → State name
- `x` → Turtle x-coordinate
- `y` → Turtle y-coordinate

Install dependencies:

```bash
pip install pandas
```

## Run the Project

```bash
python main.py
```

## Example Gameplay

```text
0/50 States Correct
What's another state's name?
> Texas

1/50 States Correct
What's another state's name?
> California
```

## Inspired By

Built as a Python practice project inspired by map quiz games and data-driven graphics projects by Angela Yu.
