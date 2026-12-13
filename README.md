# 🍓 Bobalicious: Bubble Tea Maker

**▶ Demo video:** [Watch the demo](https://queensuca-my.sharepoint.com/:v:/g/personal/25vm17_queensu_ca/IQBlLE_lHVYlSYygDj_UGPe0AYNgLk1E92gXDuWAMEziNyw?nav=eyJyZWZlcnJhbEluZm8iOnsicmVmZXJyYWxBcHAiOiJPbmVEcml2ZUZvckJ1c2luZXNzIiwicmVmZXJyYWxBcHBQbGF0Zm9ybSI6IldlYiIsInJlZmVycmFsTW9kZSI6InZpZXciLCJyZWZlcnJhbFZpZXciOiJNeUZpbGVzTGlua0NvcHkifX0&e=PhAx9W)

![Bobalicious app screenshot](assets/screenshot.png)

## About

Bobalicious is a cozy bubble tea café simulator made with Python and Pygame, with a pink Strawberry Milk theme. You design your own bubble tea by choosing the tea, milk, toppings, cup size, ice and sugar, and the cup on screen updates live as you build it. You can save your creations to your own menu, or switch to Cafe Orders mode and try to make customers' orders exactly right.

This was my final project for CISC 121.

## Features

- **Build a drink:** choose from 4 teas, 3 types of milks, 4 toppings (maximum 2), and 3 cup sizes
- **Ice and sugar sliders** that snap to 0%, 25%, 50%, 75% and 100%
- **Live cup drawing:** the tea colour mixes with the milk, the cup grows or shrinks with the size, pearls bounce, ice cubes float at the top, sugar cubes stack beside the cup, and bubbles rise
- **Price calculator** that updates with the tea, size, milk and toppings
- **Surprise Me** button that makes a random drink
- **Save Drink:** gives your drink a cute random name (like "Berry Taro Kiss") and adds it to My Menu
- **Cafe Orders mode:** 5 customer orders per shift, with up to 6 points per drink for matching the tea, milk, toppings, size, ice and sugar
- **Results screen** with your score out of 30 and your best score
- **Saving:** your menu and best score are kept in `save.json` between sessions
- **Strawberry Milk theme:** checkered pink background, strawberry slider knobs, strawberry "seed" buttons, a striped straw, and hearts that float up when you save a drink or serve a good order
- **Custom fonts and sound:** Cherry Bomb One and Quicksand fonts, plus a pop sound on every click

## How to Play

### Free Build

1. Click a **tea**, a **milk**, up to **2 toppings** and a **size**.
2. Drag the **Ice** and **Sugar** sliders.
3. Watch the price in the top-left corner.
4. Press **Save Drink** to add it to My Menu, **Surprise Me** for a random drink, or **Reset** to start over.

### Cafe Orders

1. Click **Cafe Orders** at the top.
2. Read the order ticket in the top-left corner.
3. Build the drink to match it, then press **Serve**.
4. You get 1 point for each part you match (6 points for a perfect drink).
5. After 5 orders you see your score. Press **Play Again** to start a new shift.

### Menu Prices

| Tea        | Price |
| ---------- | ----- |
| Classic    | $4.50 |
| Strawberry | $5.00 |
| Taro       | $5.25 |
| Matcha     | $6.00 |

Small −$0.50, Large +$0.75, oat milk +$0.50, each topping +$0.75.

## Installation

1. Install **Python 3** from https://www.python.org/downloads/
   (On Windows, tick **"Add python.exe to PATH"** during installation.)
2. Download this repository: click the green **Code** button, then **Download ZIP**, and unzip it.
3. Open a terminal inside the `boba-maker` folder and install the requirements:
   ```
   pip install -r requirements.txt
   ```
   (On Mac, use `pip3`.)

## How to Run

```
python main.py
```

(On Mac, use `python3 main.py`.)

## Project Structure

| File / Folder           | What it does                                                                            |
| ----------------------- | --------------------------------------------------------------------------------------- |
| `main.py`               | The app: buttons, sliders, drawing the cup, both modes, saving, and the main loop       |
| `data.py`               | Colours, teas, milks, toppings, cup sizes, prices, drink-name words and font file names |
| `assets/fonts/`         | Cherry Bomb One and Quicksand Bold font files                                           |
| `assets/pop.wav`        | The pop sound played on clicks                                                          |
| `assets/screenshot.png` | The screenshot at the top of this README                                                |
| `requirements.txt`      | The library needed to run the app (`pygame-ce`)                                         |
| `save.json`             | Created automatically when you save a drink (uploaded to GitHub)                        |

## Python Concepts Used

- **Dictionaries:** the drink, each order, every button, the menu options and the prices
- **Lists:** toppings, buttons, sliders, the saved menu and the floating hearts
- **Tuples:** colours as (R, G, B) and cup sizes as (height, price change)
- **Functions:** each feature has its own function, such as `drink_price()`, `check_order()` and `draw_cup()`
- **Conditions:** choosing button colours, checking orders, the max-2-toppings rule
- **Loops:** the main game loop, drawing the checkered background, toppings, ice and sugar
- **Random:** Surprise Me, customer orders, drink names and pearl positions
- **File I/O:** saving and loading the menu and best score with JSON

## Lessons Learned

- a Pygame app runs in a loop that keeps checking for clicks, updating things, and redrawing the screen about 60 times a second.
- using dictionaries for the drink and the orders made things a lot easier, because I could compare each part by name, like drink["tea"] and order["tea"].
- an error I had: when my size names were lowercase in data.py, the game crashed with a KeyError because main.py was still looking for "Medium" and not "medium".
- another bug was that toppings only added to the price with oat milk, because one line was indented inside the wrong if statement.
- I found out my font file was empty (0 KB) because I had created it in VS Code instead of copying the real downloaded file.
- Building the project one step at a time and testing after each step made the bugs much easier to find.

## Opportunities

- an order timer with bonus points for fast serves
- customer faces that react to the drink
- more flavours or a seasonal menu
- letting users type their own drink names
- a receipt showing the price breakdown

## Wins

- i'm most proud of how the cup changes live while you build your drink.
- the colour changes with the milk, the cup grows with the size, and the pearls bounce at the bottom.
- i also really like the Strawberry Milk theme, especially the strawberry slider knobs and the hearts that float up when you serve a perfect order.
- getting Cafe Orders mode working, with scoring and a saved best score, made it feel like a real game instead of just a builder.

## Credits

- **Fonts:** [Cherry Bomb One](https://fonts.google.com/specimen/Cherry+Bomb+One) and [Quicksand](https://fonts.google.com/specimen/Quicksand), from Google Fonts, used under the SIL Open Font License
- **Library:** [pygame-ce](https://pyga.me/)
- **Pop sound:** [made with sfxr.me]
-
