#include: colors, menu options, and prices for Bubble Tea Maker

#------colors------
pink_bg    = (255, 227, 236)   # background
check_pink = (255, 211, 225)   # checkered squares
cream      = (255, 247, 240)   # panels
berry      = (122, 46, 70)     # text
dark_berry = (90, 30, 50)      # outlines
strawberry = (247, 161, 188)   # buttons
berry_red  = (224, 96, 126)    # selected buttons, hearts
mint       = (185, 230, 211)   # hover, leaves
white      = (255, 255, 255)
glass      = (240, 248, 250)   # empty cup
pearl      = (70, 45, 35)      # tapioca pearls

#----menu options----
teas = {
    'Classic': (200, 150, 110),
    'Taro': (190, 160, 220),
    'Matcha': (150, 200, 130),
    'Strawberry': (245, 160, 180)
}

milks = {               #how much lighter the tea gets
    'No Milk': 0.0,
    'Regular': 0.45,
    'Oat': 0.35,
}

toppings = ['pearls', 'jelly', 'popping', 'pudding']
max_toppings = 2

#size name (cup height in pixels, price change)
sizes = {
    'small': (240, -0.50),
    'medium': (300, 0.00),
    'large': (350, 0.75)
}

#-----prices----
tea_price = {
    'Classic': 4.50,
    'Taro': 5.25,
    'Matcha': 6.00, 
    'Strawberry': 5.00
}
oat_milk_price = 0.50
topping_price = 0.75

#-----drink name generator----
name_start = ["Dreamy", "Berry", "Cozy", "Sunny", "Fluffy", "Sparkly", "Sleepy"]
name_end = ["Cloud", "Bliss", "Kiss",  "Swirl", "Breeze", "Blossom", "Hug", "Sundae"]

title_font_file = 'CherryBombOne-Regular.ttf'
text_font_file = 'Quicksand-Bold.ttf'

#------game-----
cafe_name = "Bobalicious"
orders_per_round = 5
points_per_order = 6       # tea, milk, toppings, size, ice, sugar



