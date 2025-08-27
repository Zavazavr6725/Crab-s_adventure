from pygame import *

class GameSprite(sprite.Sprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__()
        self.image = transform.scale(image.load(player_image), (50, 50))
        self.speed = player_speed
        self.rect = self.image.get_rect()
        self.rect.x = player_x
        self.rect.y  = player_y

    def reset(self):
        window.blit(self.image, (self.rect.x, self.rect.y))

class Player(GameSprite):
    def update(self):
        keys_pressed = key.get_pressed()

        if keys_pressed[K_w] and self.rect.y > 0:
            self.rect.y -= self.speed
        if keys_pressed[K_s] and self.rect.y < 415:
            self.rect.y += self.speed
        if keys_pressed[K_a] and self.rect.x > 0:
            self.rect.x -= self.speed
        if keys_pressed[K_d] and self.rect.x < 615:
            self.rect.x += self.speed

class Enemy(GameSprite):
    def __init__(self, player_image, player_x, player_y, player_speed):
        super().__init__(player_image, player_x, player_y, player_speed)
        self.direction = 'left'

    def update(self):
        if self.rect.x > 490:
            if self.direction == 'left':
                self.rect.x -= self.speed

        if self.rect.x <= 490:
            self.direction = 'right'

        if self.rect.x < 600:
            if self.direction == 'right':
                self.rect.x += self.speed
        
        if self.rect.x >= 600:
            self.direction = 'left'

class Wall(sprite.Sprite):
    def __init__(self, wall_x, wall_y, wall_width, wall_hight, color=(153, 153, 255)):
        self.color = color
        self.width = wall_width
        self.hight = wall_hight
        self.image = Surface((self.width, self.hight))
        self.image.fill(self.color)
        self.rect = self.image.get_rect()
        self.rect.x = wall_x
        self.rect.y = wall_y

    def draw_wall(self):
        window.blit(self.image, (self.rect.x, self.rect.y))



window  = display.set_mode((700, 500))
display.set_caption('Maze')
background = transform.scale(image.load('background.jpg'), (700, 500))
clock = time.Clock()
FPS = 60

mixer.init()
mixer.music.load('jungles.ogg')
mixer.music.play()
mixer.music.set_volume(0.01)
kick = mixer.Sound('kick.ogg')
money = mixer.Sound('money.ogg')

font.init()
font = font.SysFont("Arial", 70)

hero = Player('hero.png',10, 400 , 10) 
enemy = Enemy('cyborg.png', 600, 270, 2)
treasure = GameSprite('treasure.png',570, 400, 0)
wall_down = Wall(150, 430, 350, 10)
wall_up = Wall(150, 29, 350, 10)
wall_1 = Wall(200, 130, 10, 310)
wall_2 = Wall(300, 34, 10, 300)
wall_3 = Wall(492, 190, 10, 250)
wall_4 = Wall(300, 328, 100, 10)
wall_5 = Wall(389, 221, 100, 10)
wall_6 = Wall(389, 154, 10, 90)
wall_7 = Wall(488, 29, 10, 40)

wall_list = [wall_down, wall_up, wall_1, wall_2, wall_3, wall_4, wall_5, wall_6, wall_7]

game = True
finish = False

while game:
    clock.tick(FPS)
    window.blit(background, (0, 0))
    
    if finish != True:
        hero.reset()
        hero.update()
        enemy.reset()
        enemy.update()
        treasure.reset()
        wall_up.draw_wall()
        wall_down.draw_wall()
        wall_1.draw_wall()
        wall_2.draw_wall()
        wall_3.draw_wall()
        wall_4.draw_wall()
        wall_5.draw_wall()
        wall_6.draw_wall()
        wall_7.draw_wall()

        if sprite.collide_rect(hero, enemy):
            kick.play()
            finish = True
            win = font.render('YOU LOSE!', True, (255, 255, 0))

        if sprite.collide_rect(hero, treasure):
            money.play()
            finish = True
            win = font.render('YOU WIN!', True, (255, 255, 0))

        for wall in wall_list:
            if sprite.collide_rect(hero, wall):
                kick.play()
                hero.rect.x = (10)
                hero.rect.y = (400)

    if finish == True:
        window.blit(win, (200, 200))

    for i in event.get():
        if i.type == QUIT:
            game = False
        
        if finish == True:
       
            if i.type == KEYDOWN:
                if i.key == K_SPACE:
                    finish = False
                    hero.rect.x = (10)
                    hero.rect.y = (400)  


    display.update()