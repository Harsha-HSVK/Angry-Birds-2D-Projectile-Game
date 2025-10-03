import pygame
import math
import random

'''
# Health bar dimensions
ht_l=25
ht_b=5
# Health bar image declarations:

halfht=pygame.image.load("Half_ht_Bar.png")
halfht=pygame.transform.scale(halfht,(ht_l,ht_b))

fullht=pygame.image.load("Full_ht_Bar.png")
fullht=pygame.transform.scale(fullht,(ht_l,ht_b))



# Loading images
def load_img():
    halfht=pygame.image.load("Half_ht_Bar.png").convert_alpha()
    halfht=pygame.transform.scale(halfht,(ht_l,ht_b))

    fullht=pygame.image.load("Full_ht_Bar.png").convert_alpha()
    fullht=pygame.transform.scale(fullht,(ht_l,ht_b))
'''

# Healthbar class

class Healthbar:
    def __init__(self,x,y,w,h,max_hp):
        self.x=x
        self.y=y
        self.w=w
        self.h=h
        self.hp=max_hp
        self.max_hp=max_hp
    def draw(self,surface):
        ratio=self.hp/self.max_hp
        pygame.draw.rect(surface,"red",(self.x,self.y,self.w,self.h))
        pygame.draw.rect(surface,"green",(self.x,self.y,self.w*ratio,self.h))

# Box Quality
box_size=50
box_health=200

class wood:
    def __init__(self,x,y):
        self.pos=[x,y]
        self.size=box_size
        self.type="Wood"
        self.img=pygame.image.load("woodenbox.jpeg").convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.size,self.size))
        self.alive=True
        self.health=box_health
        self.ht=Healthbar(self.pos[0]+self.size/2+5,self.pos[1]-self.size/2,25,5,200)

    def draw(self,screen):
        if self.alive:
            screen.blit(self.img,(self.pos[0]-self.size/2,self.pos[1]-self.size/2))
            '''
            if self.health>50:
                screen.blit(fullht,(self.pos[0]+self.size/2+5,self.pos[1]-self.size/2))
            elif self.health==50:
                screen.blit(halfht,(self.pos[0]+self.size/2+5,self.pos[1]-self.size/2))
            '''
            self.ht.draw(screen)            

    def check_health(self):
        if self.health<=0:
            self.alive=False

    def reset(self):
        self.alive=True
        self.health=box_health
        self.ht.hp=box_health

class stone:
    def __init__(self,x,y):
        self.pos=[x,y]
        self.size=box_size
        self.type="Stone"
        self.img=pygame.image.load("stonebox.png").convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.size,self.size))
        self.alive=True
        self.health=box_health*3
        self.ht=Healthbar(self.pos[0]+self.size/2+5,self.pos[1]-self.size/2,25,5,600)

    def draw(self,screen):
        if self.alive:
            screen.blit(self.img,(self.pos[0]-self.size/2,self.pos[1]-self.size/2))
            '''
            if self.health>150:
                screen.blit(fullht,(self.pos[0]+self.size/2+5,self.pos[1]-self.size/2))
            elif self.health==150:
                screen.blit(halfht,(self.pos[0]+self.size/2+5,self.pos[1]-self.size/2))
            '''
            self.ht.draw(screen)


    def check_health(self):
        if self.health<=0:
            self.alive=False

    def reset(self):
        self.alive=True
        self.health=box_health*3
        self.ht.hp=box_health*3

class Glass:
    def __init__(self,x,y):
        self.pos=[x,y]
        self.size=box_size
        self.type="Glass"
        self.img=pygame.image.load("glassbox.png").convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.size,self.size))
        self.alive=True
        self.health=box_health*0.5
        self.ht=Healthbar(self.pos[0]+self.size/2+5,self.pos[1]-self.size/2,25,5,100)

    def draw(self,screen):
        if self.alive:
            screen.blit(self.img,(self.pos[0]-self.size/2,self.pos[1]-self.size/2))
            '''
            if self.health>50:
                screen.blit(fullht,(self.pos[0]+self.size/2+5,self.pos[1]-self.size/2))
            elif self.health==50:
                screen.blit(halfht,(self.pos[0]+self.size/2+5,self.pos[1]-self.size/2))
            '''
            self.ht.draw(screen)            

    def check_health(self):
        if self.health<=0:
            self.alive=False

    def reset(self):
        self.alive=True
        self.health=box_health*0.5
        self.ht.hp=box_health*0.5