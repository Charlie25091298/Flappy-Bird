import pygame


HEIGHT = 650
WIDTH = 864
TITLE = "Flappy Bird"

bird = pygame.image.load("Bird.png")
bird2 = pygame.image.load("Bird2.png")
bird3 = pygame.image.load("Bird3.png")
pipe = pygame.image.load("Pipe.png")
ground = pygame.image.load("Ground.png")
background = pygame.image.load("Background.png")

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
    def update(self) :
        if flying == True :
            self.counter +=1
            if self.counter == 100 :
                self.counter = 0
                self.index +=1
                if self.index > 2 :
                    self.index = 0
                self.image = self.animations[self.index]
                
            

gameover = False        
flying = False        
birdsprite = Bird(300,300)
spritegroup = pygame.sprite.Group()
spritegroup.add(birdsprite)
groundx = 0
groundy = 600
run = True
while run == True :
    screen.blit(background,(0,0))
    screen.blit(ground,(groundx,groundy))
    groundx -=1
    if groundx < -36 :
        groundx = 0
    spritegroup.draw(screen)
    birdsprite.update()
    for event in pygame.event.get() :
        if event.type == pygame.QUIT :
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN and flying == False and gameover == False :
            flying = True
            
            
    pygame.display.update()


