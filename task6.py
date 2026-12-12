import pygame as pg

FPS = 60
WIDTH, HEIGHT = 1000, 600
BOL1WIDTH, BOL1HEIGHT = 100, 100
BOL2WIDTH, BOL2HEIGHT = 100, 100
BROWN = (139, 69, 19)
GRAY = (169, 169, 169)
BLUE = (0, 206, 209)
ORANGE = (255, 69, 0)

pg.init()
screen = pg.display.set_mode((WIDTH, HEIGHT))  # здесь можно указать и другие настройки экрана (битовые флаги)
pg.display.set_caption("Игра")
clock = pg.time.Clock()

# здесь происходит создание игровых объектов:
background = pg.Surface((WIDTH, HEIGHT))
background.fill(BROWN)
pg.draw.rect(background, GRAY, (0, 100, WIDTH, 100))
pg.draw.rect(background, GRAY, (0, 350, WIDTH, 100))

# если надо до игрового цикла (=на самом старте игры) отобразить объекты, то отрисовываем их здесь:
bol1 = pg.Surface((BOL1WIDTH, BOL1HEIGHT), pg.SRCALPHA)
pg.draw.circle(bol1, (*BLUE, 100), (BOL1WIDTH / 2, BOL1HEIGHT / 2),25)
x1, y1 = 0, 100
khau1 = 20
bol2 = pg.Surface((BOL2WIDTH, BOL2HEIGHT), pg.SRCALPHA)
pg.draw.circle(bol2, (*ORANGE, 100), (BOL2WIDTH / 2, BOL2HEIGHT / 2),35)
x2, y2 = 0, 100
khau2 = 10

screen.blit(background, (0, 0))
screen.blit(bol1, (x1, y1))
screen.blit(bol2, (x2, y2))
pg.display.update()  # затем обновляем экран, чтобы показать изменения

# главный игровой цикл:
flag_play = True
while flag_play:
    clock.tick(FPS)  # настраиваем FPS (=частоту итераций в секунду)

    # цикл обработки событий:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            pg.quit()
            flag_play = False
            break
    if not flag_play:
        break

    x1 += khau1
    x2 += khau2
    if x1 >= WIDTH:
        khau1 = -khau1
        y1 = 350
    if x1 <= -BOL1WIDTH:
        khau1 = -khau1
        y1 = 100
    if x2 >= WIDTH:
        khau2 = -khau2
        y2 = 350
    if x2 <= -BOL2WIDTH:
        khau2 = -khau2
        y2 = 100




    screen.blit(background, (0, 0))
    screen.blit(bol1, (x1, y1))
    screen.blit(bol2, (x2, y2))
    pg.display.update()  # обновление экрана, чтобы отобразить новую перерисовку
