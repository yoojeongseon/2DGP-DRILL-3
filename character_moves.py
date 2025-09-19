from pico2d import *

from character_moves_copilot import move_in_triangle

open_canvas()

boy = load_image('character.png')
def move_right():
    print('Moving right')
    for y in range(600,0 , -5):
        draw_boy(750, y)
    pass
def move_top():
    print('Moving top')
    for x in range(0, 800, 5):
        draw_boy(x, 550)
    pass
def move_bottom():
    print('Moving botton')
    for x in range(800, 0, -5):
        draw_boy(x, 50)
    pass
def move_left():
    print('Moving left')
    for y in range(0, 600, 5):
        draw_boy(50, y)
    pass


def move_in_rectangle():
    print("Moving in rectangle")
    move_top()
    move_right()
    move_bottom()
    move_left()

    pass

def move_circle():
    print("Moving in circle")
    for deg in range(0,360):
        r = 200
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300

        draw_boy(x, y)
    pass


def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.1)


def move_in_triangle():
    print("Moving in triangle")
    for i in range(0, 100, 2):
        x = 400 + (100 - 400) * (i / 100)
        y = 500 + (100 - 500) * (i / 100)
        draw_boy(x, y)

    # 두 번째 변
    for i in range(0, 100, 2):
        x = 100 + (700 - 100) * (i / 100)
        y = 100
        draw_boy(x, y)
    # 세 번째 변
    for i in range(0, 100, 2):
        x = 700 + (400 - 700) * (i / 100)
        y = 100 + (500 - 100) * (i / 100)
        draw_boy(x, y)



while True:
    #move_in_rectangle()
    #move_circle()
    move_in_triangle()
    pass

close_canvas()
