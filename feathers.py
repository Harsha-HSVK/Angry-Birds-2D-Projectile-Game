import pygame
import math
import random

feather_life=30

class feather:
    def __init__(self,x,y,bird):
        self.pos=[x,y]
        angle=random.uniform(0,2*math.pi)
        speed=random.uniform(2,5)
        self.vel=[speed*math.cos(angle),speed*math.sin(angle)]
        self.life=feather_life
        self.size=random.randint(10,20)
        if bird.type=="Blue":
            self.image=pygame.image.load("blue_feather.png").convert_alpha()
        if bird.type=="Red":
            self.image=pygame.image.load("red_feather.png").convert_alpha()
        if bird.type=="Chuck":
            self.image=pygame.image.load("yellow_feather.png").convert_alpha()
        if bird.type=="Bomb":
            self.image=pygame.image.load("black_feather.png").convert_alpha()
        self.image=pygame.transform.scale(self.image,(self.size,self.size))
        #self.image=pygame.transform.rotate(self.image,random.uniform(0,180))
    def update(self):
        self.pos[0]+=self.vel[0]
        self.pos[1]+=self.vel[1]
        self.life-=1
        self.size=max(0,self.size-0.1)
    def draw(self,screen):
        if self.life>0:
            screen.blit(self.image,(int(self.pos[0]),int(self.pos[1])))