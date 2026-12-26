import pygame as pg # Скачиваю Pygame
import sys          # Скачиваю систему инциализации
import random
from time import sleep

true = True    # Замена True
false = False  # Замена False

width, height = 576, 1024
screen = pg.display.set_mode((width, height))
clock = pg.time.Clock()

def create_pipes():
    pipe_y = random.randint(400, 600)
    top_pipe = pipe.get_rect(midbottom=(width, pipe_y - 150))
    bottom_pipe = pipe.get_rect(midtop=(width, pipe_y + 150))
    return top_pipe, bottom_pipe

def pipe_animation():
    for p in pipes:
        if p.top <= 0:
            flip_pipe = pg.transform.flip(pipe, false, true)
            screen.blit(flip_pipe, p)
        else:
            screen.blit(pipe, p)
        p.centerx -= 4
        if pipe.centerx <= -60:
            pipes.remove(p)
        if bird_rect.colliderect(p):
            over = true

for create_sprites in range(1):
    # [normal] v1: Back
    back = pg.image.load("sprits/back.png")
    back = pg.transform.scale(back, (width, height))
    back_rect = back.get_rect(center=(width//2, height//2))

    # [normal] v2: Base

    base = pg.image.load("sprits/base.png")
    base = pg.transform.scale(base, (width, 120))
    base_rect = base.get_rect(midbottom=(width//2, height))

    # [bigger] v3: Pipe

    pipe = pg.image.load("sprits/truba.png")
    pipe = pg.transform.scale(pipe, (60, 500))
    create_pipe = pg.USEREVENT + 1
    pg.time.set_timer(create_pipe, 2000)
    pipes = []

    # [bigger] v4: Bird

    bird_up = pg.image.load("sprits/bird-up.png")
    bird_down = pg.image.load("sprits/bird-down.png")
    bird_center = pg.image.load("sprits/bird-mid.png")
    birds = [bird_up, bird_down, bird_center]
    bird_index = 0
    bird = birds[bird_index]
    bird_rect = bird.get_rect(center=(76, height//2))
    dg = 0.15                   # Гравитация по умолчанию
    gravity = dg                # Создание переменной гравитации
    fly = pg.USEREVENT          # Создание события
    pg.time.set_timer(fly, 150) # Настройка события
    bird_move = 0

FPS = 60#==================================================== <- FPS here =================================================================================================================================================================================================
play = true
over = false
print("Starting game...")
while play:
    clock.tick(FPS)
    for event in pg.event.get(): #=========================== <- Обработка событий ========================================================================================================================================================================================
        if event.type == pg.QUIT:
            play = false
            break
        if event.type == pg.KEYDOWN and over == false:
            bird_move -= 3
        if event.type == fly and over == false:
            bird_index += 1
            if bird_index > 2:
                bird_index = 0
            bird = birds[bird_index]
            bird_rect = bird.get_rect(center=bird_rect.center)
            #============================================= <- Конец обработки событий =====================================================================================================================================================================================
    if over == false:
        bird_move += gravity
        bird_rect.centery += bird_move
        bird_rotor = pg.transform.rotozoom(bird, bird_move * -6, 1)
        if bird_rect.top <= 0 or bird_rect.bottom >= height - 120:
            over = true
    else:
        play = false
        screen.blit(bird_rotor, bird_rect)
        sys.stderr.write("Stopping...\n")
        sys.stdout.flush()
        sleep(3)
        sys.exit("Game over")
    screen.blit(back, back_rect)
    screen.blit(base, base_rect)
    screen.blit(bird_rotor, bird_rect)
    pg.display.update()