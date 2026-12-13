import pygame
import json
import os
import math
import random
from data import *

pygame.init()
width,height = 960, 600
screen = pygame.display.set_mode((width, height))
pygame.display.set_caption('Bubble Tea Maker')
clock = pygame.time.Clock()

#------fonts-----
def load_font(file_name, size):
    path = 'assets/fonts/' + file_name
    if os.path.exists(path):
        return pygame.font.Font(path, size)
    return pygame.font.Font(None, size + 8) #default font if file isnt there yet

title_font = load_font(title_font_file, 34)
big_font = load_font(text_font_file, 32)
font = load_font(text_font_file, 21)
small_font = load_font(text_font_file, 16)

#--------sound------
pop_sound = None
if os.path.exists('assets/pop.wav'):
    try:
        pop_sound = pygame.mixer.Sound('assets/pop.wav')
    except pygame.error:
        print('Could not load sound')

def play_pop():
    if pop_sound:
        pop_sound.play()


#------drink being built------
drink = {
    'tea': 'Strawberry',
    'milk': 'Regular',
    'toppings': [],
    'size': 'medium',
    'ice': 50,
    'sugar': 50
}

#--------game variables-------
mode = 'FREE'
order= None
orders_done = 0
score = 0
feedback = ''
feedback_timer = 0
menu = []
best_score = 0
hearts = []

cup_bottom = 530 

#ice cube spots are measured down from the top of the drink
ice_spots = [
    (20, 15),
    (105, 5),
    (55, 65),
    (130, 75)
]

#random pearl spots, chosen ONCE so they don't jump around
pearl_spots = [
    (random.randint(128, 292),
     random.randint(482, 510)) for i in range(22)
]

#checkered background, drawn ONCE
background = pygame.Surface((width, height))
for row in range(0, height, 40):
    for col in range(0, width, 40):
        if (row // 40 + col // 40) % 2 == 0:
            color = pink_bg
        else:
            color = check_pink
        pygame.draw.rect(background, color, (col, row, 40, 40))

#------------saving-----------
def load_save():
    global menu, best_score
    if os.path.exists('save.json'):
        with open('save.json') as f:
            data = json.load(f)
        menu = data['menu']
        best_score = data['best_score']

def save_game():
    with open('save.json', 'w') as f:
        json.dump({
            'menu': menu,
            'best_score': best_score}, f)

#-----------buttons-----------
def make_button(text, x, y, w, h, group):
    return {
        'text': text,
        'rect': pygame.Rect(x, y, w, h),
        'group': group
    }

buttons = []
for i, name in enumerate(teas):
    buttons.append(make_button(name, 470 + i * 118, 108, 110, 38, "tea"))
for i, name in enumerate(milks):
    buttons.append(make_button(name, 470 + i * 118, 176, 110, 38, "milk"))
for i, name in enumerate(toppings):
    buttons.append(make_button(name, 470 + i * 118, 244, 110, 38, "topping"))
for i, name in enumerate(sizes):
    buttons.append(make_button(name, 470 + i * 118, 312, 110, 38, "size"))
buttons.append(make_button("Surprise Me", 470, 515, 140, 50, "action"))
buttons.append(make_button("Reset", 625, 515, 100, 50, "action"))
save_button = make_button("Save Drink", 740, 515, 170, 50, "action")   # becomes "Serve" in orders mode

buttons.append(save_button)
buttons.append(make_button("Free Build", 470, 18, 150, 40, "mode"))
buttons.append(make_button("Cafe Orders", 630, 18, 150, 40, "mode"))
play_again_button = make_button("Play Again", 380, 430, 200, 55, "results")


def is_selected(button):
    if button["group"] == "tea":
        return drink["tea"] == button["text"]
    if button["group"] == "milk":
        return drink["milk"] == button["text"]
    if button["group"] == "topping":
        return button["text"] in drink["toppings"]
    if button["group"] == "size":
        return drink["size"] == button["text"]
    if button["group"] == "mode":
        return (button["text"] == "Free Build") == (mode == "FREE")
    return False

def draw_button(button):
    rect = button["rect"]
    hovered = rect.collidepoint(pygame.mouse.get_pos())
    if is_selected(button):
        colour = berry_red
    elif hovered:
        colour = mint
    else:
        colour = strawberry
    pygame.draw.rect(screen, colour, rect, border_radius=16)
    pygame.draw.rect(screen, dark_berry, rect, 2, border_radius=16)
    # little strawberry seeds in the corners
    pygame.draw.circle(screen, cream, (rect.x + 10, rect.y + 9), 2)
    pygame.draw.circle(screen, cream, (rect.right - 10, rect.bottom - 9), 2)
    label = small_font.render(button["text"], True, white if colour != mint else berry)
    screen.blit(label, label.get_rect(center=rect.center))

# ---------- sliders ----------
sliders = [
    {"name": "ice", "label": "Ice", "rect": pygame.Rect(480, 395, 400, 10), "dragging": False},
    {"name": "sugar", "label": "Sugar", "rect": pygame.Rect(480, 462, 400, 10), "dragging": 
False},
]
def slider_knob_x(slider):
    rect = slider["rect"]
    return rect.x + rect.w * drink[slider["name"]] / 100

def set_slider_from_mouse(slider, mouse_x):
    rect = slider["rect"]
    percent = (mouse_x - rect.x) / rect.w * 100
    percent = max(0, min(100, percent))
    drink[slider["name"]] = round(percent / 25) * 25        # snap to 0, 25, 50, 75, 100

def draw_slider(slider):
    rect = slider["rect"]
    text = slider["label"] + ": " + str(drink[slider["name"]]) + "%"
    screen.blit(font.render(text, True, berry), (rect.x, rect.y - 30))
    pygame.draw.rect(screen, white, rect, border_radius=5)
    filled = pygame.Rect(rect.x, rect.y, slider_knob_x(slider) - rect.x, rect.h)
    pygame.draw.rect(screen, strawberry, filled, border_radius=5)
    draw_strawberry(int(slider_knob_x(slider)), rect.centery, 13)   # the knob is a strawberry!


# ---------- drink logic ----------
def mix(c1, c2, amount):
    return (int(c1[0] + (c2[0] - c1[0]) * amount),
            int(c1[1] + (c2[1] - c1[1]) * amount),
            int(c1[2] + (c2[2] - c1[2]) * amount))

def drink_colour():
    tea_colour = teas[drink["tea"]]
    return mix(tea_colour, white, milks[drink["milk"]])

def drink_price():
    price = tea_price[drink["tea"]]
    price += sizes[drink["size"]][1]
    if drink["milk"] == "Oat":
        price += oat_milk_price
    price += topping_price * len(drink["toppings"])
    return price

def toggle_topping(name):
    if name in drink["toppings"]:
        drink["toppings"].remove(name)
    elif len(drink["toppings"]) < max_toppings:
        drink["toppings"].append(name)
    else:
        show_feedback("Max " + str(max_toppings) + " toppings!")
def random_drink():
    return {"tea": random.choice(list(teas)),
            "milk": random.choice(list(milks)),
            "toppings": random.sample(toppings, random.randint(0, max_toppings)),
            "size": random.choice(list(sizes)),
            "ice": random.choice([0, 25, 50, 75, 100]),
            "sugar": random.choice([0, 25, 50, 75, 100])}
def reset_drink():
    drink["tea"] = "Strawberry"
    drink["milk"] = "Regular"
    drink["toppings"] = []
    drink["size"] = "medium"
    drink["ice"] = 50
    drink["sugar"] = 50

def make_name():
    return random.choice(name_start) + " " + drink["tea"] + " " + random.choice(name_end)

def show_feedback(text):
    global feedback, feedback_timer
    feedback = text
    feedback_timer = 120          # frames = 2 seconds

# ---------- hearts ----------
def add_hearts(amount):
    for i in range(amount):
        hearts.append({"x": random.randint(130, 290), "y": random.randint(250, 450),
                       "speed": random.uniform(1, 2.5), "life": 60})

def update_hearts():
    for heart in hearts:
        heart["y"] -= heart["speed"]
        heart["life"] -= 1
    hearts[:] = [h for h in hearts if h["life"] > 0]     # keep only hearts still alive

def draw_heart(x, y, size):
    r = size // 4
    pygame.draw.circle(screen, berry_red, (x - r, y), r)
    pygame.draw.circle(screen, berry_red, (x + r, y), r)
    pygame.draw.polygon(screen, berry_red, [(x - 2 * r, y + 1), (x + 2 * r, y + 1), (x, y + 2 * r 
+ 3)])

def draw_strawberry(x, y, size):
    pygame.draw.circle(screen, berry_red, (x, y + size // 4), size)
    pygame.draw.polygon(screen, (110, 190, 140), [(x - size, y - size // 2), (x, y - size // 4),
                                                  (x + size, y - size // 2), (x, y - size)])
    for dx, dy in [(-5, 2), (4, 0), (0, 8), (-3, 12), (5, 11)]:
        if abs(dx) < size and dy < size:
            pygame.draw.circle(screen, cream, (x + dx, y + dy), 1)


# ---------- cafe orders mode ----------
def new_order():
    global order
    order = random_drink()


def start_orders():
    global mode, orders_done, score
    mode = "ORDERS"
    orders_done = 0
    score = 0
    reset_drink()
    new_order()


def check_order():
    points = 0
    if drink["tea"] == order["tea"]:
        points += 1
    if drink["milk"] == order["milk"]:
        points += 1
    if sorted(drink["toppings"]) == sorted(order["toppings"]):
        points += 1
    if drink["size"] == order["size"]:
        points += 1
    if drink["ice"] == order["ice"]:
        points += 1
    if drink["sugar"] == order["sugar"]:
        points += 1
    return points                  # out of points_per_order


def serve():
    global score, orders_done, mode, best_score
    points = check_order()
    score += points
    orders_done += 1
    if points == points_per_order:
        show_feedback("Perfect! +" + str(points))
        add_hearts(15)
    elif points >= 4:
        show_feedback("Pretty good! +" + str(points))
        add_hearts(5)
    else:
        show_feedback("Hmm... +" + str(points))
    play_pop()
    reset_drink()
    if orders_done == orders_per_round:
        mode = "RESULTS"
        if score > best_score:
            best_score = score
            save_game()
    else:
        new_order()


def order_text(o):
    topping_text = ", ".join(o["toppings"]) if o["toppings"] else "no toppings"
    return [o["size"] + " " + o["tea"] + " tea, " + o["milk"].lower(),
            topping_text,
            "Ice " + str(o["ice"]) + "%,  Sugar " + str(o["sugar"]) + "%"]


# ---------- handling clicks ----------
def handle_click(pos):
    global mode
    if mode == "RESULTS":
        if play_again_button["rect"].collidepoint(pos):
            start_orders()
        return

    for slider in sliders:
        if slider["rect"].inflate(0, 30).collidepoint(pos):
            slider["dragging"] = True
            set_slider_from_mouse(slider, pos[0])

    for button in buttons:
        if not button["rect"].collidepoint(pos):
            continue
        group, text = button["group"], button["text"]
        if group == "tea":
            drink["tea"] = text
            play_pop()
        elif group == "milk":
            drink["milk"] = text
            play_pop()
        elif group == "topping":
            toggle_topping(text)
            play_pop()
        elif group == "size":
            drink["size"] = text
            play_pop()
        elif text == "Surprise Me":
            drink.update(random_drink())
        elif text == "Reset":
            reset_drink()
        elif text == "Save Drink":
            name = make_name()
            menu.append({"name": name, "price": drink_price()})
            save_game()
            show_feedback("Saved: " + name)
            add_hearts(8)
        elif text == "Serve":
            serve()
        elif text == "Free Build":
            mode = "FREE"
            reset_drink()
        elif text == "Cafe Orders":
            start_orders()


# ---------- drawing the cup ----------
def draw_cup(time):
    cup_height = sizes[drink["size"]][0]
    cup = pygame.Rect(110, cup_bottom - cup_height, 200, cup_height)
    liquid_top = cup.y + cup_height * 0.15                 # cup is 85% full
    liquid = pygame.Rect(cup.x, liquid_top, cup.w, cup.bottom - liquid_top)

    pygame.draw.rect(screen, glass, cup, border_bottom_left_radius=40, border_bottom_right_radius=40)
    pygame.draw.rect(screen, drink_colour(), liquid, border_bottom_left_radius=40, border_bottom_right_radius=40)

    # toppings (bottom of the cup)
    if "pudding" in drink["toppings"]:
        pygame.draw.rect(screen, (250, 215, 120), (cup.x, cup_bottom - 50, cup.w, 50),
                         border_bottom_left_radius=40, border_bottom_right_radius=40)
    if "pearls" in drink["toppings"]:
        for x, y in pearl_spots:
            bounce = math.sin(time * 0.004 + x) * 2
            pygame.draw.circle(screen, pearl, (x, int(y + bounce)), 9)
    if "popping" in drink["toppings"]:
        for x, y in pearl_spots[::2]:
            pygame.draw.circle(screen, berry_red, (x + 6, y - 40), 8)
            pygame.draw.circle(screen, white, (x + 3, y - 43), 2)
    if "jelly" in drink["toppings"]:
        for x, y in pearl_spots[1::3]:
            pygame.draw.rect(screen, (250, 250, 200), (x - 6, y - 80, 16, 16), border_radius=4)

    # ice cubes (more ice = more cubes), floating near the top of the drink
    for i in range(drink["ice"] // 25):
        dx, dy = ice_spots[i]
        ice = pygame.Surface((40, 40), pygame.SRCALPHA)
        pygame.draw.rect(ice, (255, 255, 255, 140), ice.get_rect(), border_radius=8)
        screen.blit(ice, (cup.x + dx, liquid_top + dy))

    # rising bubbles
    for i in range(5):
        y = liquid.bottom - (time * 0.05 + i * 60) % (liquid.h - 20)
        pygame.draw.circle(screen, white, (cup.x + 30 + i * 35, int(y)), 4, 1)

    # cup outline, straw and lid
    pygame.draw.rect(screen, dark_berry, cup, 4, border_bottom_left_radius=40, border_bottom_right_radius=40)
    pygame.draw.rect(screen, berry_red, (250, cup.y - 45, 22, cup_height - 40), border_radius=8)    # straw
    for stripe in range(cup.y - 35, cup.y - 10, 14):
        pygame.draw.rect(screen, white, (250, stripe, 22, 6))
    pygame.draw.ellipse(screen, white, (100, cup.y - 20, 220, 40))                         # lid
    pygame.draw.ellipse(screen, dark_berry, (100, cup.y - 20, 220, 40), 3)

    # sweetness: sugar cubes stacked beside the cup
    for i in range(drink["sugar"] // 25):
        pygame.draw.rect(screen, white, (330, cup_bottom - 24 - i * 28, 24, 24), border_radius=4)
        pygame.draw.rect(screen, dark_berry, (330, cup_bottom - 24 - i * 28, 24, 24), 2, border_radius=4)


# ---------- drawing each screen ----------
def draw_labels():
    screen.blit(font.render("Tea", True, berry), (472, 80))
    screen.blit(font.render("Milk", True, berry), (472, 148))
    screen.blit(font.render("Toppings (max " + str(max_toppings) + ")", True, berry), (472, 216))
    screen.blit(font.render("Size", True, berry), (472, 284))


def draw_free_info():
    screen.blit(title_font.render(cafe_name, True, berry_red), (24, 10))
    draw_strawberry(310, 32, 14)
    price = "$" + format(drink_price(), ".2f")
    screen.blit(big_font.render(price, True, berry), (26, 56))
    screen.blit(small_font.render("My Menu:", True, berry), (150, 64))
    for i, item in enumerate(menu[-2:]):        # show the newest 2
        line = item["name"] + "  $" + format(item["price"], ".2f")
        screen.blit(small_font.render(line, True, berry), (150, 84 + i * 19))


def draw_order_ticket():
    ticket = pygame.Rect(20, 12, 420, 118)
    pygame.draw.rect(screen, white, ticket, border_radius=12)
    pygame.draw.rect(screen, dark_berry, ticket, 2, border_radius=12)
    title = "Order " + str(orders_done + 1) + " of " + str(orders_per_round) + "    Score: " + str(score)
    screen.blit(font.render(title, True, berry_red), (35, 20))
    for i, line in enumerate(order_text(order)):
        screen.blit(small_font.render(line, True, berry), (35, 52 + i * 22))
    draw_strawberry(415, 34, 11)


def draw_results():
    panel = pygame.Rect(230, 120, 500, 380)
    pygame.draw.rect(screen, cream, panel, border_radius=24)
    pygame.draw.rect(screen, dark_berry, panel, 3, border_radius=24)
    title = title_font.render("Shift over!", True, berry_red)
    screen.blit(title, title.get_rect(center=(480, 185)))
    lines = ["Score: " + str(score) + " / " + str(orders_per_round * points_per_order),
             "Best: " + str(best_score)]
    for i, line in enumerate(lines):
        text = big_font.render(line, True, berry)
        screen.blit(text, text.get_rect(center=(480, 265 + i * 55)))
    for i in range(5):
        draw_strawberry(380 + i * 50, 380, 12)
    draw_button(play_again_button)


def draw(time):
    screen.blit(background, (0, 0))
    if mode == "RESULTS":
        draw_results()
        return

    pygame.draw.rect(screen, cream, (450, 70, 490, 515), border_radius=24)
    pygame.draw.rect(screen, strawberry, (450, 70, 490, 515), 3, border_radius=24)
    draw_cup(time)
    draw_labels()
    for button in buttons:
        draw_button(button)
    for slider in sliders:
        draw_slider(slider)

    if mode == "FREE":
        draw_free_info()
    else:
        draw_order_ticket()

    for heart in hearts:
        draw_heart(int(heart["x"]), int(heart["y"]), 16)

    if feedback_timer > 0:
        text = font.render(feedback, True, berry_red)
        screen.blit(text, text.get_rect(center=(210, 568)))


# ---------- main loop ----------
def main():
    global feedback_timer
    load_save()
    running = True
    while running:
        clock.tick(60)
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                running = False
            elif event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
                handle_click(event.pos)
            elif event.type == pygame.MOUSEMOTION:
                for slider in sliders:
                    if slider["dragging"]:
                        set_slider_from_mouse(slider, event.pos[0])
            elif event.type == pygame.MOUSEBUTTONUP:
                for slider in sliders:
                    slider["dragging"] = False

        # in orders mode, "Save Drink" becomes "Serve"
        save_button["text"] = "Serve" if mode == "ORDERS" else "Save Drink"

        if feedback_timer > 0:
            feedback_timer -= 1
        update_hearts()
        draw(pygame.time.get_ticks())
        pygame.display.flip()
    pygame.quit()


if __name__ == "__main__":
    main()