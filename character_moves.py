from pico2d import *

open_canvas()

boy = load_image('character.png')


def move_in_rectangle():
    print("Moving in rectangle")
    pass

def move_circle():
    print("Moving in circle")
    for deg in range(0,360):
        r = 200
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300


        clear_canvas_now()
        boy.draw_now(x,y)
        delay(0.1)
    pass


while True:
    move_in_rectangle()
    move_circle()
    pass

close_canvas()
