from pico2d import *

open_canvas()

boy = load_image('character.png')


def move_in_rectangle():
    print("Moving in rectangle")
    pass

def move_circle():
    print("Moving in circle")
    clear_canvas_now()
    boy.draw_now(400,300)
    delay(0.1)
    pass


while True:
    move_in_rectangle()
    move_circle()
    pass

close_canvas()
