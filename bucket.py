from pprint import pp

import pygame as pg
from collections import deque
class paint_bucket:
    def flood_fill(surface:pg.SurfaceType,old_color_pos:tuple,new_color:tuple):
        if surface.get_at(old_color_pos) == new_color:
            return surface
        pixArray = pg.PixelArray(surface)
        pixArraySize = pixArray.shape
        dire = [(1,0),(-1,0),(0,1),(0,-1)]
        q = deque()
        old_color = surface.get_at(old_color_pos)
        oColor0 = pg.Color(old_color)
        oColor0.a = 255
        q.append(old_color_pos)
        pg.display.set_caption("WORKING! PLEASE WAIT!")
        while q:
            x,y = q.popleft()
            for dx,dy in dire:
                nx = x + dx
                ny = y + dy
                if (0 <= nx < pixArraySize[0]) and (0 <= ny < pixArraySize[1]) and pixArray[nx,ny] == surface.map_rgb(old_color):
                    pixArray[nx,ny] = new_color
                    q.append((nx,ny))
                else:
                    pass
        temp = pixArray.make_surface()
        pixArray.close()
        return temp

if __name__ == "__main__":
    screen = pg.display.set_mode((500,500))
    temp = pg.Surface((500,500),pg.SRCALPHA,32)
    while True:
        pg.display.set_caption("TEST")
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                break
        mPos = pg.mouse.get_pos()
        mState = pg.mouse.get_pressed()
        if mState[0]:
            pg.draw.circle(screen,(255,0,0),mPos,15)
        elif mState[1]:
            paint_bucket.flood_fill(screen,mPos,(0,0,255,255))
        elif mState[2]:
            pg.draw.circle(screen,(0,0,0),mPos,15)
        pg.display.update()