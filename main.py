import tkinter.messagebox
import pygame as pg
from math import sin,cos
import random as r
import sys,tkinter,asyncio
from bucket import paint_bucket as pb
from button import button_creator as button
from button_functions import button_fuctions as bf
from bouning_ball import bouncing_ball as bb

class update: #Updates the brush surfaces.
        def circle(surface:pg.SurfaceType,color:list):
            surface.fill((255,255,255,0))
            rect = surface.get_rect()
            x,y = rect.center
            r = rect.width / 2
            pg.draw.circle(surface,color,(x,y),r)
        def square(surface:pg.SurfaceType,color:list):
            surface.fill(color)
        def triangle(surface:pg.SurfaceType,color:list):
            surface.fill((255,255,255,0))
            pg.draw.polygon(surface,color,[(0,surface.get_height()),
                                           (surface.get_width()/2,0),
                                           (surface.get_width(),surface.get_height())])
        def star(surface:pg.SurfaceType,color:list):
            surface.fill((255,255,255,0))
            width = surface.get_width()
            center_x = width/2
            center_y = width/2
            points = [
                (center_x, center_y - 0.48*width),
                (center_x + 0.14*width, center_y - 0.15*width),
                (center_x + 0.46*width, center_y - 0.15*width),
                (center_x + 0.18*width, center_y + 0.06*width),
                (center_x + 0.29*width, center_y + 0.39*width),
                (center_x, center_y + 0.18*width),
                (center_x - 0.29*width, center_y + 0.39*width),
                (center_x - 0.18*width, center_y + 0.06*width),
                (center_x - 0.46*width, center_y - 0.15*width),
                (center_x - 0.14*width, center_y - 0.15*width),
                (center_x, center_y - 0.48*width),  # repeat first point if you want closure
                ]
            pg.draw.polygon(surface,color,points)
#----------------------------------------------------------------
SCREEN = pg.display.set_mode((1000,500))
CANVAS_SURF = pg.surface.Surface((500,500),pg.SRCALPHA,32)
CANVAS_SURF.fill((255,255,255))
pg.display.set_caption("Tank paint v.6")
#----------------------------------------------------------------
color = [0,0,0,255]
buttons = [
           button((500,0),(50,50),(255,0,0),(150,0,0),(100,0,0),"Red",(0,0,0),"RED"),
           button((550,0),(50,50),(0,0,255),(0,0,150),(0,0,100),"Blue",(0,0,0),"BLUE"),
           button((600,0),(50,50),(0,255,0),(0,150,0),(0,100,0),"Green",(0,0,0),"GREEN"),
           button((650,0),(50,50),(255,255,255),(150,150,150),(100,100,100),"White",(0,0,0),"WHITE"),
           button((700,0),(50,50),(90,90,90),(50,50,50),(10,10,10),"Black",(255,255,255),"BLACK"),
           button((650,275),(50,50),(255,0,0),(150,0,0),(100,0,0),"RED+",(0,0,0),"RED+"),
           button((700,275),(50,50),(255,0,0),(150,0,0),(100,0,0),"RED-",(0,0,0),"RED-"),
           button((750,275),(50,50),(0,0,255),(0,0,150),(0,0,100),"BLUE+",(0,0,0),"BLUE+"),
           button((802,275),(50,50),(0,0,255),(0,0,150),(0,0,100),"BLUE-",(0,0,0),"BLUE-"),
           button((649,325),(50,50),(0,255,0),(0,150,0),(0,100,0),"GREEN+",(0,0,0),"GREEN+"),
           button((700,325),(50,50),(0,255,0),(0,150,0),(0,100,0),"GREEN-",(0,0,0),"GREEN-"),
           button((750,325),(50,50),(150,25,250),(108,2,122),(81,2,92),"ALPHA+",(0,0,0),"ALPHA+"),
           button((800,325),(50,50),(150,25,250),(108,2,122),(81,2,92),"ALPHA-",(0,0,0),"ALPHA-"),
           button((950,0),(50,50),(255,255,0),(150,150,0),(100,100,0),"SAVE",(0,0,0),"SAVE"),
           button((500,450),(50,50),(255,40,90),(150,30,60),(100,20,40),"Circle",(0,0,0),"CIRCLE"),
           button((550,450),(50,50),(255,40,90),(150,30,60),(100,20,40),"Square",(0,0,0),"SQUARE"),
           button((600,450),(50,50),(255,40,90),(150,30,60),(100,20,40),"Triangle",(0,0,0),"TRIANGLE"),
           button((650,450),(50,50),(255,40,90),(150,30,60),(100,20,40),"Star",(0,0,0),"STAR"),
           button((700,450),(50,50),(255,40,90),(150,30,60),(100,20,40),"Bucket",(0,0,0),"PAINT BUCKET"),
           button((750,450),(50,50),(255,40,90),(150,30,60),(100,20,40),"Ball",(0,0,0),"BALL")]
#----------------------------------------------------------------
size = 15
player_x,player_y = 500,250
brush_num = 0
PLAYER_SPEED = 2.5
BRUSHES = [pg.Surface((size,size),pg.SRCALPHA,32),#Circle
           pg.Surface((size,size),pg.SRCALPHA,32),#Square
           pg.Surface((size,size),pg.SRCALPHA,32),#Triangle
           pg.Surface((size,size),pg.SRCALPHA,32),#Star
           ]
brush_names = ["CIRCLE",
               "SQUARE",
               "TRIANGLE",
               "STAR",
               "PAINT BUCKET",
               "BALL"]
Button_keys = [["RED","BLUE","GREEN","WHITE","BLACK"],#Keys for the set colors
               ["CIRCLE","SQUARE","TRIANGLE","STAR","PAINT BUCKET","BALL"],#Brushes or the two other that use brush_num
               [["RED+","RED-"],["BLUE+","BLUE-"],["GREEN+","GREEN-"],["ALPHA+","ALPHA-"]],# For the color incrementors.
               ["SAVE"] #other speciel buttons
               ]
#----------------------------------------------------------------
CLOCK = pg.time.Clock()
FPS = 120
angle = r.random()
color_rect = pg.Rect([725,225,50,50])
def angle_line(player_x=500,player_y=250,angle=0.0):
        dx = player_x + 50 *-cos(angle)
        dy = player_y - 50 * sin(angle)
        return (dx,dy)
#----------------------------------------------------------------
async def main():
    while True:
        Brush_updater = {"CIRCLE":update.circle(BRUSHES[0],color),
                 "SQUARE":update.square(BRUSHES[1],color),
                 "TRIANGLE":update.triangle(BRUSHES[2],color),
                 "STAR":update.star(BRUSHES[3],color)}
        CLOCK.tick(FPS)
        SCREEN.fill((255,255,255),[0,0,500,500])
        SCREEN.blit(CANVAS_SURF,(0,0))
        SCREEN.fill((190,190,190),[500,0,500,500])
        pg.draw.rect(SCREEN,color,color_rect)
        pg.display.set_caption(f"Tank Paint v.6 | Brush: {brush_names[brush_num]} | Size: {size} | Color: {color}")
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()
            if event.type == pg.KEYDOWN:
                if event.key == pg.K_0:
                    brush_num = 0
                    Brush_updater[brush_names[brush_num]]
                if event.key == pg.K_1:
                    brush_num = 1
                    Brush_updater[brush_names[brush_num]]
                if event.key == pg.K_2:
                    brush_num = 2
                    Brush_updater[brush_names[brush_num]]
                if event.key == pg.K_3:
                    brush_num = 3
                    Brush_updater[brush_names[brush_num]]
                if event.key == pg.K_4:
                    brush_num = 4
                if event.key == pg.K_5:
                    brush_num = 5
            if event.type == pg.MOUSEBUTTONDOWN:
                tkinter.messagebox.showinfo("CONTROLS:","""UP/DOWN arrow keys: Moves the player forwards and backwards
LEFT/RIGHT: Moves the angle (the line on the player circle)
Z: Draws on the canvas
X: Erases drawings on the canvas
C: When hovering over a button use this key to select the option on the button
W: Increases the size of the selected brush
S: Decreases the size of the selected brush
""")
        for button1 in buttons:
            button_pressed,key = button1.processing((player_x,player_y))
            button1.render(SCREEN)
            if button_pressed:
                if key in Button_keys[0]:# Preset colors
                    color = bf(CANVAS_SURF).processes(key)
                elif key in Button_keys[1]:#Brushes
                    brush_num = Button_keys[1].index(key)
                    if brush_num <4:
                        Brush_updater[brush_names[brush_num]]
                elif any(key in k for k in Button_keys[2]):#Color adjusters.
                    indL=0
                    for i in range(len(Button_keys[2])):
                        if key in Button_keys[2][i]:
                            indL = i
                            break
                    if color[indL] < 0:
                        color[indL] *= -1
                    elif color[indL] >= 255.5:
                        color[indL] = 255
                    if color[indL] >= 0 and color[indL] <= 255 :
                        color[indL] += bf(None).processes(key)
                elif key in Button_keys[3]:
                    bf(CANVAS_SURF).processes(key)
        KEYS = pg.key.get_pressed()
        if KEYS[pg.K_LEFT]:
            angle -= 0.1
        if KEYS[pg.K_RIGHT]:
            angle += 0.1
        if KEYS[pg.K_UP]:
            player_x -= PLAYER_SPEED *cos(angle)
            player_y -= PLAYER_SPEED *sin(angle)
        elif KEYS[pg.K_DOWN]:
            player_x += PLAYER_SPEED *cos(angle)
            player_y += PLAYER_SPEED *sin(angle)
        if KEYS[pg.K_z]:
            if brush_num <4:
                shape = BRUSHES[brush_num]
                pos = shape.get_rect(center = (player_x,player_y))
                CANVAS_SURF.blit(shape,pos)
            else:
                if brush_num ==4 and player_x<=500:#paint bucket
                    CANVAS_SURF.blit(pb.flood_fill(CANVAS_SURF,(int(player_x),int(player_y)),tuple(color)),(0,0))
                elif brush_num == 5:
                    bb(SCREEN,CANVAS_SURF,size,tuple(color)).run(5)
        elif KEYS[pg.K_x]:
            pg.draw.circle(CANVAS_SURF,(255,255,255),(player_x,player_y),size)
        if KEYS[pg.K_w] and not (size >= 256):
            size += 1
            for i in range(len(BRUSHES)):
                BRUSHES[i] = pg.transform.scale(BRUSHES[i],(size,size))
        elif KEYS[pg.K_s] and not (size < 1):
            size -= 1
            for i in range(len(BRUSHES)):
                BRUSHES[i] = pg.transform.scale(BRUSHES[i],(size,size))
                Brush_updater[brush_names[i]]
        if (player_x < 15) or (player_x >985):
            if player_x < 15:
                player_x = 15
            elif player_x > 985:
                player_x = 985
        if (player_y < 15) or (player_y > 485):
            if player_y < 15:
                player_y = 15
            elif player_y > 485:
                player_y = 485
        pg.draw.circle(SCREEN,(150,0,150),(player_x,player_y),15)
        pg.draw.line(SCREEN,(255,0,0),(player_x,player_y),angle_line(player_x,player_y,angle),2)
        pg.display.update()
        await asyncio.sleep(0)

asyncio.run(main())