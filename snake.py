import pygame as pg
from random import randrange

pg.init()

WINDOW = 500
TILE_SIZE = 50
RANGE = (TILE_SIZE // 2, WINDOW - TILE_SIZE // 2, TILE_SIZE)
get_random_position = lambda: [randrange(*RANGE), randrange(*RANGE)]
snake = pg.rect.Rect([0, 0, TILE_SIZE - 2, TILE_SIZE - 2])
snake.center = get_random_position()
lenght = 1
segments = [snake.copy()]
snake_dir = (0, 0)
time = 0
food = snake.copy()
food.center = get_random_position()
WHITE = (255, 255, 255)

JetBrainsMono = "/home/yasmin/snake/fonts/ttf/JetBrainsMono-Bold.ttf"
font_large = pg.font.Font(JetBrainsMono, 64)

WINDOW = int(input("Inserir Tamanho do Jogo -> "))
time_step = int(input("Inserir Velocidade do Jogo (Quanto maior, mais lento) -> "))
snake_color = str(input("Qual a Cor da Cobrinha? "))
food_color = str(input("Qual a Cor da Comida? "))

screen = pg.display.set_mode([WINDOW]*2)
clock = pg.time.Clock()
dirs = {pg.K_w: 1, pg.K_s: 1, pg.K_a: 1, pg.K_d: 1}

def draw_text(text, font, color, surface, x, y):
    textobj = font.render(text, True, color)
    textrect = textobj.get_rect()
    textrect.center = (x, y)
    surface.blit(textobj, textrect)

while True:
    for event in pg.event.get():
        if event.type == pg.QUIT:
            exit()
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_w and dirs[pg.K_w]:
                snake_dir = (0, -TILE_SIZE)
                dirs = {pg.K_w: 1, pg.K_s: 0, pg.K_a: 1, pg.K_d: 1}
            if event.key == pg.K_s and dirs[pg.K_s]:
                snake_dir = (0, TILE_SIZE)
                dirs = {pg.K_w: 0, pg.K_s: 1, pg.K_a: 1, pg.K_d: 1}
            if event.key == pg.K_a and dirs[pg.K_a]:
                snake_dir = (-TILE_SIZE, 0)
                dirs = {pg.K_w: 1, pg.K_s: 1, pg.K_a: 1, pg.K_d: 0}
            if event.key == pg.K_d and dirs[pg.K_d]:
                snake_dir = (TILE_SIZE, 0)
                dirs = {pg.K_w: 1, pg.K_s: 1, pg.K_a: 0, pg.K_d: 1}
    screen.fill('black')
    # Check Borders and Self-Eating
    self_eating = pg.Rect.collidelist(snake, segments[:-1]) != -1
    if snake.left < 0 or snake.right > WINDOW or snake.top < 0 or snake.bottom > WINDOW or self_eating:
        draw_text('GAME OVER!', font_large, WHITE, screen, WINDOW/2, WINDOW/2)
        if event.type == pg.KEYDOWN:
            if event.key == pg.K_RETURN:
                snake.center, food.center = get_random_position(), get_random_position()
                lenght, snake_dir = 1, (0, 0)
                dirs = {pg.K_w: 1, pg.K_s: 1, pg.K_a: 1, pg.K_d: 1}
                segments = [snake.copy()]
    # Check Food
    if snake.center == food.center:
        while True:
            food.center = get_random_position()
    # Verifica se a comida colidiu com qualquer segmento da cobra
            if food.collidelist(segments) == -1:
                break
        lenght += 1
    # Draw Food
    pg.draw.rect(screen, food_color, food)
    # Draw Snake
    [pg.draw.rect(screen, snake_color, segment) for segment in segments]
    # Move Snake
    running = True
    time_now = pg.time.get_ticks()
    if time_now - time > time_step:
        time = time_now
        snake.move_ip(snake_dir)
        segments.append(snake.copy())
        segments = segments[-lenght:]
    pg.display.flip()
    clock.tick(60)
