import pygame
import random
import math

bird_size=15

class Red:
    def __init__(self,x,y):
        self.type="Red"
        self.pos=[x,y]
        self.draw_pos=[x,y]
        self.size=bird_size
        self.vel=[0,0]
        self.power=100
        self.img=pygame.image.load("bird_red.png").convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.size*2,self.size*2))
        self.alive=True
        self.disappearing=False
        self.dragging=False
        self.launched=False
        self.can_drag=True
        self.hit_bounds=False

    def draw(self,screen):
        if self.alive:
            screen.blit(self.img,(self.draw_pos[0]-self.size,self.draw_pos[1]-self.size))

    def reset(self,position):
        self.pos=position.copy()
        self.vel=[0,0]
        self.dragging=False
        self.launched=False
        self.alive=True
        self.disappearing=False
        self.can_drag=True
        self.hit_bounds=False

class Blue:
    def __init__(self,x,y):
        self.type="Blue"
        self.pos=[x,y]
        self.draw_pos=[x,y]
        self.size=bird_size
        self.vel=[0,0]
        self.power=100
        self.img=pygame.image.load("bird_blue.png").convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.size*2,self.size*2))
        self.alive=True
        self.disappearing=False
        self.dragging=False
        self.launched=False
        self.can_drag=True
        self.hit_bounds=False

    def draw(self,screen):
        if self.alive:
            screen.blit(self.img,(self.draw_pos[0]-self.size,self.draw_pos[1]-self.size))

    def reset(self,position):
        self.pos=position.copy()
        self.vel=[0,0]
        self.dragging=False
        self.launched=False
        self.alive=True
        self.disappearing=False
        self.can_drag=True
        self.hit_bounds=False


class Bomb:
    def __init__(self,x,y):
        self.type="Bomb"
        self.pos=[x,y]
        self.draw_pos=[x,y]
        self.size=bird_size
        self.vel=[0,0]
        self.explosion_radius=50
        self.power=75
        self.exp_power=100
        self.img=pygame.image.load("bird_bomb.png").convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.size*2,self.size*2))
        self.alive=True
        self.disappearing=False
        self.exploding=False
        self.dragging=False
        self.launched=False
        self.can_drag=True
        self.hit_bounds=False

    def draw(self,screen):
        if self.alive:
            screen.blit(self.img,(self.draw_pos[0]-self.size,self.draw_pos[1]-self.size))

    def reset(self,position):
        self.pos=position.copy()
        self.vel=[0,0]
        self.dragging=False
        self.launched=False
        self.alive=True
        self.disappearing=False
        self.exploding=False
        self.can_drag=True
        self.hit_bounds=False

    def explosion(self,boxes):
        exp_rect=pygame.Rect(self.pos[0]-self.explosion_radius,self.pos[1]-self.explosion_radius,self.explosion_radius*2,self.explosion_radius*2)

        for box in boxes:
            box_rect=box_rect=pygame.Rect(box.pos[0]-box.size/2,box.pos[1]-box.size/2,box.size,box.size)
            if exp_rect.colliderect(box_rect):
                if box.alive:
                    box.health-=self.exp_power

class Chuck:
    def __init__(self,x,y):
        self.type="Chuck"
        self.pos=[x,y]
        self.draw_pos=[x,y]
        self.size=bird_size
        self.vel=[0,0]
        self.power=50
        self.ability_power=150
        self.activated=False
        self.img=pygame.image.load("bird_chuck.jpg").convert_alpha()
        self.img=pygame.transform.scale(self.img,(self.size*2,self.size*2))
        self.alive=True
        self.disappearing=False
        self.dragging=False
        self.launched=False
        self.can_drag=True
        self.hit_bounds=False

    def draw(self,screen):
        if self.alive:
            screen.blit(self.img,(self.draw_pos[0]-self.size,self.draw_pos[1]-self.size))

    def reset(self,position):
        self.pos=position.copy()
        self.vel=[0,0]
        self.dragging=False
        self.launched=False
        self.alive=True
        self.disappearing=False
        self.can_drag=True
        self.hit_bounds=False
        self.speedup=False
        self.activated=False

    def ability(self):
        if self.launched and pygame.mouse.get_pressed()[0]==1 and self.activated==False:
            self.activated=True
            self.vel[0]*=3
            self.vel[1]*=3
        
            