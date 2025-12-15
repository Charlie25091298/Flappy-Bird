import pygame
pygame.init()
import random
pipefrequency = 2000
pipegap = 200
last_pipe = pygame.time.get_ticks()-pipefrequency
HEIGHT = 650
WIDTH = 864
TITLE = "Flappy Bird"

bird = pygame.image.load("Bird.png")
bird2 = pygame.image.load("Bird2.png")
bird3 = pygame.image.load("Bird3.png")
pipe = pygame.image.load("Pipe.png")
ground = pygame.image.load("Ground.png")
background = pygame.image.load("Background.png")
restartbutton = pygame.image.load("Restart.png")

screen = pygame.display.set_mode((WIDTH,HEIGHT))
pygame.display.set_caption(TITLE)

class Bird(pygame.sprite.Sprite) :
    def __init__(self,x,y):
        super().__init__()
        self.animations = [bird,bird2,bird3]
        self.index = 0
        self.counter = 0
        self.image = self.animations[self.index]
        self.rect = self.image.get_rect()
        self.rect.x = x
        self.rect.y = y
        self.velocity = 0
    def update(self) :
        if flying == True :
            self.counter +=1
            if self.counter == 100 :
                self.counter = 0
                self.index +=1
                if self.index > 2 :
                    self.index = 0
                self.image = self.animations[self.index]
            if self.velocity < 1 :    
                self.velocity += 0.1
            self.rect.y += self.velocity    
class Pipe(pygame.sprite.Sprite) :
    def __init__(self,x,y,pos):
        super().__init__()
        self.image = pipe
        self.rect = self.image.get_rect()
        if pos == -1 :
            self.rect.topleft = x,y
        elif pos == 1 :
            self.image = pygame.transform.flip(self.image,False,True)
            self.rect.bottomleft = x,y
    def update(self) :
        self.rect.x -=1 
        if self.rect.right < 0 :
            self.kill()  
        
score = 0
font = pygame.font.SysFont("ariel",100)
gameover = False        
flying = False        
birdsprite = Bird(300,300)
spritegroup = pygame.sprite.Group()
spritegroup.add(birdsprite)
pipespritegroup = pygame.sprite.Group()

rb_rect = restartbutton.get_rect()
rb_rect.topleft = 325,432
groundx = 0
groundy = 600
run = True
while run == True :
    screen.blit(background,(0,0))
    if gameover == True :
        screen.blit(restartbutton,(rb_rect.topleft))
    text = font.render(f"Score:{score}",True,"white") 
    screen.blit(text,(100,0))
    if flying == True :
        groundx -=0.5
        if groundx < -36 :
            groundx = 0
        currenttime = pygame.time.get_ticks()
        if currenttime - last_pipe >= pipefrequency :
             gap = random.randint(-150,150)
             bottompipe = Pipe(900,400+gap,-1)
             toppipe = Pipe(900,200+gap,1)
             pipespritegroup.add(bottompipe)
             pipespritegroup.add(toppipe)
             last_pipe = currenttime
    
    spritegroup.draw(screen)
    pipespritegroup.draw(screen)
    spritegroup.update()
    if flying == True :
        pipespritegroup.update()
    screen.blit(ground,(groundx,groundy))
    if pygame.sprite.groupcollide(spritegroup,pipespritegroup,False,False):
        gameover = True
    if birdsprite.rect.y >= 565 :
        gameover = True
        flying = False
    if flying == True and len(pipespritegroup) > 0:    
        if birdsprite.rect.x == pipespritegroup.sprites()[0].rect.x :    
            score +=1
    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN and flying == False and gameover == False :
            flying = True
        if event.type == pygame.KEYDOWN :
            if event.key == pygame.K_SPACE and gameover == False :
                birdsprite.velocity = -4  
        if event.type == pygame.MOUSEBUTTONDOWN and gameover == True :
            birdsprite.rect.x = 300
            birdsprite.rect.y = 300
            score = 0
            flying = False
            gameover = False
            pipespritegroup.empty() 
            
    pygame.display.update()


