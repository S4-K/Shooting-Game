#Create your own shooter
from pygame import *
from random import randint


lost = 0
score = 0
win_width = 700
win_height = 500
window = display.set_mode((win_width, win_height))
display.set_caption("SHOOTING GAME")
background = transform.scale(image.load("galaxy.jpg"), (700, 500))

mixer.init()
mixer.music.load('space.ogg')
mixer.music.play()
fire = mixer.Sound('fire.ogg')
fire.play()

font.init()
style = font.SysFont('Arial', 36)
font = font.SysFont('Arial', 70)
win = font.render(
    'YOU WIN', True, (164, 255, 0)
)
lose = font.render(
    'YOU LOSE', True, (245, 3, 3)
)


clock = time.Clock()
FPS = 60

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (65, 65))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y = player_y
    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))
        
class Player(GameSprite):
   # method for controlling the sprite with keyboard arrows
   def update(self):
       keys = key.get_pressed()
       if keys[K_LEFT] and self.rect.x > 5:
           self.rect.x -= self.speed
       if keys[K_RIGHT] and self.rect.x < win_width - 80:
           self.rect.x += self.speed
   # the "fire" method
   def fire(self):
       bullet = Bullet('bullet.png', self.rect.centerx - 33, self.rect.top, 15)
       bullets.add(bullet)
       fire.play()

class Bullet(GameSprite):
    def update(self):
        self.rect.y -= self.speed
        if self.rect.y < 0:
            self.kill()

class Enemy(GameSprite):
    def update(self):
        global lost
        self.rect.y += self.speed
        if self.rect.y > win_height:
            self.rect.x = randint(80, win_width - 80)
            self.rect.y = 0
            lost = lost + 1

ship = Player('rocket.png', 340, 420, 5)
monsters = sprite.Group()
bullets = sprite.Group()

for i in range (1, 5):
    ufo = Enemy('ufo.png', randint(80, win_width - 80), -40, randint(1, 3))
    monsters.add(ufo)

game = True
finish = False
while game:
    

    for e in event.get():
        if e.type == QUIT:
            game = False
        elif e.type == KEYDOWN:
            if e.key == K_SPACE:
                ship.fire()

    if finish != True:

        window.blit(background, (0, 0))
        sprites_list = sprite.spritecollide(
            ship, monsters, False
        )
        if sprites_list or lost >= 3:
            finish = True
            window.blit(lose, (230, 200))
        if score >= 100:
            finish = True
            window.blit(win, (230, 200))
        text_lose = style.render(
            'Missed: ' + str(lost), 1, (255, 255, 255)
        )
        text_score = style.render(
            'Score: ' + str(score), 1, (255, 255, 255)
        )
        
        ship.update()
        ship.reset()

        monsters.draw(window)
        monsters.update()
        bullets.draw(window)
        bullets.update()
        window.blit(text_lose, (10,20))
        window.blit(text_score, (10,50))
        collides = sprite.groupcollide(bullets, monsters, True, True)
        for c in collides:
            score = score + 1
            fire.play()
            
            monster = Enemy('ufo.png', randint(80, win_width - 80), -40, randint(1, 3)) 
            monsters.add(monster)
        display.update()
        clock.tick(FPS)