from pico2d import *
import math

open_canvas()

boy = load_image('character.png')

def draw_boy(x: float, y: float):
    clear_canvas_now()
    boy.draw_now(x, y)
    delay(0.1)

def move_right(start_x, start_y, length):
    print('Moving right')
    for x in range(start_x, start_x + length, 5):
        draw_boy(x, start_y)

def move_left(start_x, start_y, length):
    print('Moving left')
    for x in range(start_x, start_x - length, -5):
        draw_boy(x, start_y)

def move_up(start_x, start_y, length):
    print('Moving up')
    for y in range(start_y, start_y + length, 5):
        draw_boy(start_x, y)

def move_down(start_x, start_y, length):
    print('Moving down')
    for y in range(start_y, start_y - length, -5):
        draw_boy(start_x, y)

def move_in_rectangle():
    print("Moving in rectangle")
    # 시작점: (100, 100), 크기: 700x500
    move_right(100, 100, 700)  # 아래쪽 가로선
    move_up(800, 100, 500)     # 오른쪽 세로선
    move_left(800, 600, 700)   # 위쪽 가로선
    move_down(100, 600, 500)   # 왼쪽 세로선

def move_in_triangle():
    print("Moving in triangle")
    # 삼각형의 세 꼭지점: (400,500), (100,100), (700,100)
    # 첫 번째 변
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
        draw_boy(x,y)

def move_in_circle():
    print("Moving in circle")
    # 원의 중심: (400, 300), 반지름: 200
    for deg in range(0, 360, 2):
        r = 200
        x = r * math.cos(math.radians(deg)) + 400
        y = r * math.sin(math.radians(deg)) + 300
        draw_boy(x, y)

def main_loop():
    while True:
        move_in_rectangle()
        move_in_triangle()
        move_in_circle()

main_loop()
close_canvas()
