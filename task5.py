import pygame as pg
import random
import pygame

pygame.init()
WIDTH, HEIGHT = 800, 600
screen = pg.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("фарик")

WHITE = (255, 255, 255)
RED = (255, 50, 50)
R = 30


def get_random_pos():
    x = random.randint(R, WIDTH - R)
    y = random.randint(R, HEIGHT - R)
    return x, y



ball_x, ball_y = get_random_pos()
r = R
cnt = 0
screen.fill(WHITE)
pg.draw.circle(screen, RED, (ball_x, ball_y), r)

run = True
while run:
    cnt += 1

    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            run = False
            break
        elif event.type == pg.MOUSEBUTTONDOWN and event.button in (4, 5):
            d = ((ball_x - event.pos[0]) ** 2 + (ball_y - event.pos[1]) ** 2) ** 0.5
            if event.button == 4:
                if d <= r:
                    if cnt >= 2:
                        if r <= 150:
                            r += 1
                            cnt = 0
            if event.button == 5:
                if d <= r:
                    if cnt >= 2:
                        if r >= 10:
                            r -= 1
                            cnt = 0
    if not run:
        break

    pressed = pg.mouse.get_pressed()
    if pressed[1]:
        x1, y1 = pg.mouse.get_pos()
        d = ((ball_x - x1) ** 2 + (ball_y - y1) ** 2) ** 0.5
        if d <= r:
            ball_x, ball_y = get_random_pos()
            r = R
    if pressed[0]:
        x1, y1 = pg.mouse.get_pos()
        d = ((ball_x - x1) ** 2 + (ball_y - y1) ** 2) ** 0.5
        if d <= r:
            if cnt >= 5:
                if r <= 150:
                    r += 1
                    cnt = 0
    if pressed[2] :
        x1, y1 = pg.mouse.get_pos()
        d = ((ball_x - x1) ** 2 + (ball_y - y1) ** 2) ** 0.5
        if d <= r:
           if cnt >= 5:
               if r >= 10:
                    r -= 1
                    cnt = 0


    screen.fill(WHITE)
    pg.draw.circle(screen, RED, (ball_x, ball_y), r)
    pg.display.update()
