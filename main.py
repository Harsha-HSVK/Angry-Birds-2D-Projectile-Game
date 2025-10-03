import pygame
import math
import random

import birds
import boxes
import feathers
import button


WIDTH,HEIGHT=1500,750

screen=pygame.display.set_mode((WIDTH,HEIGHT))
clock=pygame.time.Clock()
running=True
FPS=60
#boxes.load_img()
gravity=0.5
friction=0.99
e=0.1

logo_img=pygame.image.load("logo_img.png").convert_alpha()
logo_img=pygame.transform.scale(logo_img,(300,100))

bird_pos_1=[320,525]
bird_pos_2=[1170,525]

feather_life=30
feathers_list=[]

game_state="Start_Menu"

game_over=False

start_img=pygame.image.load("start_image.png").convert_alpha()
start_button=button.Button(700,370,start_img,0.3)

'''
Quit_img=pygame.image.load("exit_image.png").convert_alpha()
Quit_button=button.Button(700,550,Quit_img,1)
'''

Instructions_image=pygame.image.load("instructions_img.png").convert_alpha()
Instructions_button=button.Button(630,450,Instructions_image,0.6)

back_img=pygame.image.load("back_image.png").convert_alpha()
back_button=button.Button(10,10,back_img,0.2)

Instructions_image1=pygame.image.load("instructions-1.png").convert_alpha()
Instructions_image1=pygame.transform.scale(Instructions_image1,(800,600))

Instructions_image2=pygame.image.load("instructions-2.png").convert_alpha()
Instructions_image2=pygame.transform.scale(Instructions_image2,(800,600))

Instructions_image3=pygame.image.load("instructions-3.png").convert_alpha()
Instructions_image3=pygame.transform.scale(Instructions_image3,(800,600))

Instructions_image4=pygame.image.load("instructions-4.png").convert_alpha()
Instructions_image4=pygame.transform.scale(Instructions_image4,(800,600))

instruction_page=1

Button_1_image=pygame.image.load("but1.png")
Button_1_image=pygame.transform.scale(Button_1_image,(20,20))
Button_1_button=button.Button(100,250,Button_1_image,1)

Button_2_image=pygame.image.load("but2.png").convert_alpha()
Button_2_image=pygame.transform.scale(Button_2_image,(20,20))
Button_2_button=button.Button(100,350,Button_2_image,1)

Button_3_image=pygame.image.load("but2.png").convert_alpha()
Button_3_image=pygame.transform.scale(Button_3_image,(20,20))
Button_3_button=button.Button(100,450,Button_3_image,1)

Button_4_image=pygame.image.load("but2.png").convert_alpha()
Button_4_image=pygame.transform.scale(Button_4_image,(20,20))
Button_4_button=button.Button(100,550,Button_4_image,1)

slingshot_img_1=pygame.image.load("slingshot1.png").convert_alpha()
slingshot_img_1=pygame.transform.scale(slingshot_img_1,(slingshot_img_1.width*0.3,slingshot_img_1.height*0.3))
slingshot_img_2=pygame.image.load("slingshot2.png").convert_alpha()
slingshot_img_2=pygame.transform.scale(slingshot_img_2,(slingshot_img_2.width*0.3,slingshot_img_2.height*0.3))

game_img=pygame.image.load("game_image.png")
game_img=pygame.transform.scale(game_img,(WIDTH,HEIGHT))

def proj_path(pos,vel):
    global gravity,friction,e
    x,y=pos[0],pos[1]
    velp=vel.copy()
    positions=[]
    for i in range(30):
        velp[1]+=gravity
        x+=velp[0]
        y+=velp[1]
        velp[0]*=friction
        velp[1]*=friction
        positions.append([x,y])
    for i, position in enumerate(positions):
        r=5
        alpha=255 - int(i*255/len(positions))
        trail_surf=pygame.Surface((r*2,r*2),pygame.SRCALPHA)
        pygame.draw.circle(trail_surf,(0,0,0,alpha),(r,r),r)
        screen.blit(trail_surf,(position[0]-r,position[1]-r))

def hit(bird,box):
    bird_rect=pygame.Rect(bird.pos[0]-bird.size,bird.pos[1]-bird.size,bird.size*2,bird.size*2)
    box_rect=pygame.Rect(box.pos[0]-box.size/2,box.pos[1]-box.size/2,box.size,box.size)
    if bird_rect.colliderect(box_rect):
        if box.alive:
            return True
        '''for i in range(10):
            new_pos=[bird.pos[0]+bird.vel[0]*0.01*i,bird.pos[1]+bird.vel[1]*0.01*i]
            new_bird_rect=pygame.Rect(new_pos[0]-bird.size,new_pos[1]-bird.size,bird.size*2,bird.size*2)
            if new_bird_rect.colliderect(box_rect):
                return True'''
    return False

def hit_bound(bird):
    if bird.pos[0]+bird.size==WIDTH or bird.pos[1]+bird.size==HEIGHT:
        bird.can_drag=False
        bird.hit_bounds=True

def bird_assign(bird_pos):
    numb=random.randint(1,100)
    if numb<=10:
        return birds.Bomb(*bird_pos)
    elif numb>10 and numb<=25:
        return birds.Chuck(*bird_pos)
    elif numb>25 and numb<=50:
        return birds.Blue(*bird_pos)
    else:
        return birds.Red(*bird_pos)
    
    

    
def draw_text(text,font,colour,x,y):
    img = font.render(text,True,colour)
    screen.blit(img,(x,y))

def winning(boxlist,winning_text):
    global name1,name2
    box_alive=[b.alive for b in boxlist]
    if boxlist==boxes1:
        winner="2"
    elif boxlist==boxes2:
        winner="1"
    if True not in box_alive:
        if winner=="1":
            if name1!="":
                winning_text+=name1+" has Won!"
            else:
                winning_text+="Player 1 has Won!"
        elif winner=="2":
            if name2!="":
                winning_text+=name2+" has Won!"
            else:
                winning_text+="Player 2 has Won!"
        draw_text(winning_text,font,"black",500,230)
        return True
    return False

sprite_sheet=pygame.image.load("Firework.png").convert_alpha()
sheet_width,sheet_height=sprite_sheet.get_size()
frames=[]
frame_timer=0
frames_no=0
nr=5
nc=6

def firework(frames):
    global frame_timer,frames_no
    frame_timer+=1
    if frame_timer>5:
        frame_timer=0
        frames_no+=1
        if frames_no>=len(frames):
            frames_no=0
    screen.blit(frames[frames_no],(300,70))
    screen.blit(frames[frames_no],(100,170))
    screen.blit(frames[frames_no],(400,250))
    screen.blit(frames[frames_no],(1200,330))
    screen.blit(frames[frames_no],(180,390))
    screen.blit(frames[frames_no],(1100,200))
    screen.blit(frames[frames_no],(1300,80))
    screen.blit(frames[frames_no],(900,100))
    screen.blit(frames[frames_no],(550,120))

for row in range(nr):
    for col in range(nc):
        frame_rect=pygame.Rect((col*sheet_width)/nc,(row*sheet_height)/nr,sheet_width/nc,sheet_height/nr)
        frame=sprite_sheet.subsurface(frame_rect).copy()
        frame=pygame.transform.scale(frame,(100,100))
        frames.append(frame)


pygame.init()


font=pygame.font.SysFont("arialblack",50)

winning_text=""

name_font=pygame.font.SysFont("arialblack",50)
name_active=(1, 46, 117)
name_passive=(104, 161, 252)
colour1=name_passive
colour2=name_passive
name1_active=False
name2_active=False
name1_rect=pygame.Rect(450,250,200,60)
name2_rect=pygame.Rect(850,250,200,60)
name1=""
name2=""

print(start_img.get_width(),start_img.get_height())


while running:
    print(pygame.mouse.get_pos())
    if game_state=="Start_Menu":
        winning_text=""
        screen.fill("black")
        screen.blit(game_img,(0,0))
        screen.blit(logo_img,(580,90))
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
            if event.type==pygame.MOUSEBUTTONDOWN:
                if name1_rect.collidepoint(event.pos):
                    name1_active=True
                if not name1_rect.collidepoint(event.pos):
                    name1_active=False
                if name2_rect.collidepoint(event.pos):
                    name2_active=True
                if not name2_rect.collidepoint(event.pos):
                    name2_active=False
            if name1_active:
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_BACKSPACE:
                        name1=name1[:-1]
                    elif event.key==pygame.K_RETURN:
                        name1_active=False
                    else:
                        name1+=event.unicode
            if name2_active:
                if event.type==pygame.KEYDOWN:
                    if event.key==pygame.K_BACKSPACE:
                        name2=name2[:-1]
                    elif event.key==pygame.K_RETURN:
                        name2_active=False
                    else:
                        name2+=event.unicode
        if start_button.draw(screen):
            game_state="Game"

            player="1"

            box10=boxes.Glass(100,650)
            box11=boxes.wood(100,600)
            box12=boxes.stone(100,550)
            box13=boxes.Glass(100,500)
            box14=boxes.wood(100,450)
            box15=boxes.wood(150,650)
            box16=boxes.stone(150,600)
            box17=boxes.wood(150,550)
            box18=boxes.wood(150,500)
            box19=boxes.Glass(150,450)

            box20=boxes.Glass(1400,650)
            box21=boxes.wood(1400,600)
            box22=boxes.stone(1400,550)
            box23=boxes.Glass(1400,500)
            box24=boxes.wood(1400,450)
            box25=boxes.wood(1350,650)
            box26=boxes.stone(1350,600)
            box27=boxes.wood(1350,550)
            box28=boxes.wood(1350,500)
            box29=boxes.Glass(1350,450)

            box_list=[box10,box11,box12,box13,box14,box15,box16,box17,box18,box19,box20,box21,box22,box23,box24,box25,box26,box27,box28,box29]
            boxes1=[box10,box11,box12,box13,box14,box15,box16,box17,box18,box19]
            boxes2=[box20,box21,box22,box23,box24,box25,box26,box27,box28,box29]

            if player=="1":
                bird_pos=bird_pos_1
            else:
                bird_pos=bird_pos_2
            bird=bird_assign(bird_pos)
            if player=="2":
                bird.img=pygame.transform.flip(bird.img,True)

        '''
        if Quit_button.draw(screen):
            running=False
            '''
        if Instructions_button.draw(screen):
            game_state="Instructions"
        name1_surf=name_font.render(name1,True,"white")
        name2_surf=name_font.render(name2,True,"white")
        if name1_active:
            colour1=name_active
        else:
            colour1=name_passive
        if name2_active:
            colour2=name_active
        else:
            colour2=name_passive
        pygame.draw.rect(screen,colour1,name1_rect,5)
        pygame.draw.rect(screen,colour2,name2_rect,5)
        screen.blit(name1_surf,(name1_rect.x+10,name1_rect.y-5))
        screen.blit(name2_surf,(name2_rect.x+10,name2_rect.y-5))
        name1_rect.w=max(name1_surf.get_width()+20,200)
    if game_state=="Instructions":
        screen.fill("white")
        if back_button.draw(screen):
            game_state="Start_Menu"
        if Button_1_button.draw(screen):
            instruction_page=1
            screen.blit(Instructions_image1,(400,100))
        if Button_2_button.draw(screen):
            instruction_page=2
            screen.blit(Instructions_image2,(400,100))
        if Button_3_button.draw(screen):
            instruction_page=3
            screen.blit(Instructions_image3,(400,100))
        if Button_4_button.draw(screen):
            instruction_page=4
            screen.blit(Instructions_image4,(400,100))
        if instruction_page==1:
            screen.blit(Instructions_image1,(400,100))
        if instruction_page==2:
            screen.blit(Instructions_image2,(400,100))
        if instruction_page==3:
            screen.blit(Instructions_image3,(400,100))
        if instruction_page==4:
            screen.blit(Instructions_image4,(400,100))
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
        
    if game_state=="Game":
        screen.fill((51, 63, 82))
        if winning(boxes1,winning_text):
            game_over=True
            firework(frames)
        if winning(boxes2,winning_text):
            game_over=True
            firework(frames)
        if back_button.draw(screen):
            game_state="Start_Menu"
        for event in pygame.event.get():
            if event.type==pygame.QUIT:
                running=False
            elif event.type==pygame.MOUSEBUTTONDOWN:
                mouse_pos=pygame.mouse.get_pos()
                dist=math.hypot(mouse_pos[0]-bird.pos[0],mouse_pos[1]-bird.pos[1])
                if dist<bird.size and bird.can_drag:
                    bird.dragging=True
                    bird.launched=False
                    bird.vel=[0,0]
            elif event.type==pygame.MOUSEBUTTONUP:
                if bird.dragging:
                    mouse_pos=pygame.mouse.get_pos()
                    bird.vel[0]=(bird.pos[0]-mouse_pos[0])*0.2
                    bird.vel[1]=(bird.pos[1]-mouse_pos[1])*0.2
                    bird.dragging=False
                    bird.launched=True
            
            elif event.type==pygame.KEYDOWN:
                if event.key==pygame.K_r:
                    bird.reset(bird_pos)
                    for b in box_list:
                        b.reset()
                if event.key==pygame.K_t:
                    bird.reset(bird_pos)
        if bird.dragging:
            mouse_pos=pygame.mouse.get_pos()
            bird_velp=[(bird.pos[0]-mouse_pos[0])*0.2,(bird.pos[1]-mouse_pos[1])*0.2]
            pygame.draw.line(screen,"brown",bird.pos,mouse_pos,bird.size)
            proj_path(bird.pos,bird_velp)
            bird.draw_pos=mouse_pos
        else:
            bird.draw_pos=bird.pos
        
        if bird.launched:
            bird.vel[1]+=gravity
            bird.pos[0]+=bird.vel[0]
            bird.pos[1]+=bird.vel[1]

            bird.vel[0]*=friction
            bird.vel[1]*=friction

            if bird.pos[0]<bird.size or bird.pos[0]>WIDTH-bird.size:
                bird.vel[0]=(abs(bird.vel[0])/bird.vel[0])*(-3)
                bird.pos[0]=max(bird.size,min(bird.pos[0],WIDTH-bird.size))

            if bird.pos[1]>HEIGHT-bird.size:
                bird.pos[1]=HEIGHT-bird.size
                bird.vel[1]*=-e
                bird.vel[0]*=0.1
        if bird.type=="Chuck":
            bird.ability()
        box_hit=[hit(bird,b) for b in box_list]
        if True in box_hit and not bird.disappearing:
            bird.disappearing=True
            bird.alive=False
            if bird.type=="Bomb":
                bird.explosion(box_list)
            disappear_time=0
            for i in range(len(box_hit)):
                if box_hit[i]:
                    if bird.type=="Blue":
                        if box_list[i].type=="Stone":
                            box_list[i].health-=bird.power*2
                            box_list[i].ht.hp-=bird.power*2
                        else:
                            box_list[i].health-=bird.power
                            box_list[i].ht.hp-=bird.power

                    if bird.type in ["Bomb","Red"]:
                        box_list[i].health-=bird.power
                        box_list[i].ht.hp-=bird.power
                    if bird.type=="Chuck":
                        if bird.activated:
                            box_list[i].health-=bird.ability_power
                            box_list[i].ht.hp-=bird.ability_power
                        else:
                            box_list[i].health-=bird.power
                            box_list[i].ht.hp-=bird.power
            for i in range(5):
                feathers_list.append(feathers.feather(bird.pos[0],bird.pos[1],bird))
        if bird.disappearing and disappear_time<=feather_life:
            disappear_time+=1
        if bird.disappearing and disappear_time>feather_life and game_over==False:
            disappear_time=0
            if player=="1":
                player="2"
                bird_pos=bird_pos_2
            else:
                player="1"
                bird_pos=bird_pos_1
            bird.reset(bird_pos)
            bird=bird_assign(bird_pos)
        for f in feathers_list:
            f.update()
            f.draw(screen)
            if f.life<0:
                feathers_list.remove(f)
        
        hit_bound(bird)

        if bird.hit_bounds and abs(bird.vel[0])<0.1 and abs(bird.vel[1])<0.1 and game_over==False:
            if player=="1":
                player="2"
                bird_pos=bird_pos_2
            else:
                player="1"
                bird_pos=bird_pos_1
            bird.reset(bird_pos)
            bird=bird_assign(bird_pos)

        pygame.draw.rect(screen, (45, 150, 75), (0, 625, 1500, 125))

        if player=="1":
            bird.draw(screen)
            screen.blit(slingshot_img_1,(250,500))
            screen.blit(slingshot_img_2,(1107,500))
        elif player=="2":
            screen.blit(slingshot_img_1,(250,500))
            screen.blit(slingshot_img_2,(1107,500))
            bird.draw(screen)
        screen.blit(name1_surf,(10,70))
        screen.blit(name2_surf,(WIDTH-10-name2_surf.get_width(),70))

        for b in box_list:
            b.check_health()
            b.draw(screen)

    pygame.display.flip()
    clock.tick(FPS)

pygame.quit()