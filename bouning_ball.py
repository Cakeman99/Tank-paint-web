import pygame as pg
import math,sys,datetime
import random as r
class bouncing_ball:
    def __init__(self,screen:pg.SurfaceType,surface:pg.SurfaceType,size=15,sColor=[255,0,0,255])->None:
        """
        :parm screen  The main screen of the program\n
        :parm surface The surface to show alpha and other stuff\n
        :parm sColor  The starting color of the ball\n
        :parm size    The size of the bouncing ball\n
        """
        self.screen = screen
        self.surface = surface
        self.sColor = sColor
        self.size = size
    def angle_y_tb(self,cx,cy):
        will_flip = r.choice([True,False])
        newX = r.uniform(-250,250) - cx
        if newX == 0:
            newX += 0.1
        newY = r.uniform(-250,250) - cy
        if newY == 0:
            newY += 0.1
        new_angle = math.atan(newY/newX)
        if cy <= self.size-1:
            if new_angle > 0:
                new_angle *= -1
        elif cy >= self.surface.get_height() - self.size:
            if new_angle < 0:
                new_angle *= -1
        if will_flip:
            new_angle = (math.pi - new_angle)
        return new_angle
    def angle_x_lr(self,cx,cy):
        newX = r.uniform(-250,500) - cx
        if newX == 0:
            newX += 0.1
        newY = r.uniform(-250,500) - cy
        if newY == 0:
            newY += 0.1
        if cx <= self.size-1:
            newAngle = (math.pi - math.atan(newY/newX))
        elif cx >= self.surface.get_width()-self.size:
            newAngle = math.atan(newY/newX)
        return newAngle
    def angle_line(self,player_x=500,player_y=250,angle=0.0):
        dx = player_x + 50 *-math.cos(angle)
        dy = player_y - 50 * math.sin(angle)
        return (dx,dy)
    def run(self,mins:int):
        """
        :parm mins int How long the bouncing ball lasts for.
        """
        timer = mins * 60 * 1000
        base_color = self.sColor
        next_color = [r.randint(0,255),r.randint(0,255),r.randint(0,255),r.randint(20,255)]
        CLOCK = pg.time.Clock()
        FPS = 120
        angle = 90
        speed = [1,2]
        step = 1
        step_num = 6*FPS
        force_stop = False
        x,y = self.surface.get_width()/2, self.surface.get_height()/2
        while timer != 0:
            CLOCK.tick(FPS)
            timer -= 1
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit()
                    break
                if event.type == pg.KEYDOWN:
                    if event.key == pg.K_ESCAPE or event.key == pg.K_q:
                        force_stop = True
            x -= speed[0] * math.cos(angle)
            y -= speed[1] * math.sin(angle)
            if x <= self.size-1 or  x >= self.surface.get_width()-self.size:
                angle = self.angle_x_lr(x,y)
                angleTest = self.angle_line(x,y,angle)
                if angleTest[0] >= self.surface.get_width():
                    while angleTest[0] >= self.surface.get_width():
                        angle = self.angle_x_lr(x,y)
                        angleTest = self.angle_line(x,y,angle)
                        pass
            if y <= self.size-1 or y >= self.surface.get_height()-self.size:
                angle = self.angle_y_tb(x,y)
                angleTest = self.angle_line(x,y,angle)
                if angleTest[1] >= self.surface.get_height():
                    while angleTest[1] >= self.surface.get_height():
                        angle = self.angle_y_tb(x,y)
                        angleTest = self.angle_line(x,y,angle)
                if angleTest[1] <= self.size:
                    while angleTest[1] <= self.size:
                        angle = self.angle_y_tb(x,y)
                        angleTest = self.angle_line(x,y,angle)
            if force_stop == True:
                break
            step +=1
            if step < step_num:
                self.sColor = [sc +(((ec-sc)/step_num)*step) for sc,ec in zip(base_color,next_color)]
            else:
                step = 1
                base_color = next_color
                next_color = [r.randint(0,255),r.randint(0,255),r.randint(0,255),r.randint(20,255)]
            pg.draw.circle(self.surface,self.sColor,(x,y),self.size)
            self.screen.blit(self.surface,(0,0))
            self.surface.fill((255,255,255,0))
            pg.display.set_caption(f"Tank paint v.6 | Brush: BOUNCING BALL | size: {self.size} | time left: {str(datetime.timedelta(milliseconds=timer))[:-4][2:]}")
            pg.display.update()
if __name__ == "__main__":
    screen = pg.display.set_mode((1000,500))
    surface = pg.Surface((1000,500),pg.SRCALPHA,32)
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()
                break
            if event.type == pg.KEYDOWN:
                bouncing_ball(screen,surface).run(6)