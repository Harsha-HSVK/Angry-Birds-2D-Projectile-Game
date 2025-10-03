import pygame

sprite_sheet=pygame.image.load("Fireworks.png").convert_alpha()
sheet_width,sheet_height=sprite_sheet.get_size()
frames=[]

nr=5
nc=6

for row in range(nr):
    for col in range(nc):
        frame_rect=pygame.Rect((col*sheet_width)/nc,(row*sheet_height)/nr,sheet_width/nc,sheet_height/nr)
        frame=sprite_sheet.subsurface(frame_rect).copy()
        frames.append(frame)