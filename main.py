import pgzrun
import random

WIDTH = 512
HEIGHT = 512
TITLE = "Papper survival"
FPS = 30

bg = Actor("fon")
mode = "menu"

player = Actor("f_player")
player.pos = (256, 256)
player.health = 100
player.attack = 5
player.speed = 3
player.score = 0

enemies = []
hps = []
swords = []

def draw():
    global mode, enemies, swords, hps
    if mode == "game":
        bg.draw()
        player.draw()

        for hp in hps:
            hp.draw()

        for sword in swords:
            sword.draw()

        for i in range(len(enemies)):
            enemies[i].draw()

        screen.draw.text(f"HP: {player.health}", (10, 10), color="blue")
        screen.draw.text(f"SCORE: {player.score}", (10, 50), color="black")

    if mode == "end":
        bg.draw()
        screen.draw.text(
            "Что-бы начать игру заново нажмите ENTER",
            center=(WIDTH / 2, HEIGHT / 2),
            color="red",
            fontsize=30,
        )
        
def update(dt):
    global mode

    if mode == 'menu':
        enemies.clear()
        hps.clear()
        swords.clear()
        create_enemies()
        create_hp()
        create_swords()
        mode = 'game'

    if mode == "game":
        if keyboard.DOWN:
            player.image = "f_player"
            player.y += player.speed
        if keyboard.UP:
            player.image = "b_player"
            player.y -= player.speed
        if keyboard.LEFT:
            player.image = "l_player"
            player.x -= player.speed
        if keyboard.RIGHT:
            player.image = "r_player"
            player.x += player.speed

        if keyboard.SPACE:
            for enemy in enemies:
                if player.colliderect(enemy):
                    animate(enemy, tween='bounce_end',
                            pos=(enemy.x + 50, enemy.y), duration=0.5)
                    enemy.health -= player.attack

        move_enemies()
        check_collision()
        get_hp()
        get_swords()
        victory()

    if mode == "end":
        if keyboard.RETURN:
            restart_game()

def check_collision():
    for i in range(len(enemies)):
        if player.colliderect(enemies[i]):
            player.health -= enemies[i].attack

            if enemies[i].health <= 0:
                player.score += 1

                enemies[i].pos = (random.randint(0, 512), random.randint(0, 512))
                enemies[i].health = 5

def move_enemies():
    for i in range(len(enemies)):
        if enemies[i].x < player.x:
            enemies[i].image = "r_enemy"
            enemies[i].x += enemies[i].speed
        if enemies[i].x > player.x:
            enemies[i].image = "l_enemy"
            enemies[i].x -= enemies[i].speed
        if enemies[i].y < player.y:
            enemies[i].image = "f_enemy"
            enemies[i].y += enemies[i].speed
        if enemies[i].y > player.y:
            enemies[i].image = "b_enemy"
            enemies[i].y -= enemies[i].speed

def get_swords():
    for i in range(len(swords)):
        if player.colliderect(swords[i]):
            player.attack += 1
            swords[i].pos = (random.randint(50, 462), random.randint(50, 462))

def get_hp():
    for i in range(len(hps)):
        if player.colliderect(hps[i]):
            player.health += 10
            if player.health > 100:
                player.health = 100
            hps[i].pos = (random.randint(50, 462), random.randint(50, 462))

def create_swords():
    for i in range(3):
        sword = Actor("sword")
        sword.pos = (random.randint(50, 462), random.randint(50, 462))
        swords.append(sword)

def create_hp():
    for i in range(3):
        hp = Actor("hp")
        hp.pos = (random.randint(50, 462), random.randint(50, 462))
        hps.append(hp)
        
def create_enemies():
    global enemies
    for i in range(5):
        enemy = Actor("f_enemy")
        enemy.pos = (random.randint(50, 512), random.randint(50, 512))
        enemy.attack = random.randint(1, 5)
        enemy.health = 30
        enemy.speed = 0.5
        enemies.append(enemy)

def restart_game():
    global mode
    player.pos = (256, 256)
    player.health = 100
    player.score = 0
    mode = "menu"

def victory():
    global mode
    if player.health <= 0:
        mode = "end"

pgzrun.go()