import pygame as pg
import random as r
pg.font.init()
class button_creator:
    def __init__(self,button_pos:tuple=(0,0),button_size:tuple=(50,50),
                 button_colorN:tuple=(255,255,255),
                 button_colorH:tuple=(130,130,130),
                 button_colorP:tuple=(100,100,100),
                 button_text:str="",
                 button_textC:tuple=(0,0,0),
                 button_key:str="")->None:
        self.button_rect = pg.Rect(button_pos[0],button_pos[1],button_size[0],button_size[1])
        self.button_key = button_key
        self.button_size = button_size
        self.button_pos = button_pos
        self.button_colors = {"normal":button_colorN,
                              "hover" :button_colorH,
                              "pressed":button_colorP}
        self.button_states = ["normal","hover","pressed"]
        self.button_state = 0
        self.button_text_color = button_textC
        self.button_border_color = (r.randint(0,255),r.randint(0,255),r.randint(0,255))
        button_txt_size = int(self.text_fitting(button_text,button_size))
        self.font = pg.font.SysFont("Times new roman",button_txt_size)
        self.button_text = self.font.render(button_text,True,button_textC)
    def text_fitting(self,button_text="",button_size=(50,50)):
        max_text_size = 100
        min_text_size = 5
        while max_text_size >= min_text_size-1:
            font = pg.font.SysFont("Arial",max_text_size,True)
            text_surf = font.render(button_text,True,(0,0,0))
            if text_surf.get_width() <= button_size[0] and text_surf.get_height() <= button_size[1]:
                return max_text_size
            max_text_size -= 4
        return 14
    def processing(self,player_pos=(0,0)):
        keys = pg.key.get_pressed()
        self.button_state = 0
        if self.button_rect.collidepoint(player_pos):
            self.button_state = 1
            if keys[pg.K_c]:
                self.button_state = 2
                return (True,self.button_key)
            else:
                return (False,"")
        else:
            return (False,"")
    def render(self,surface:pg.SurfaceType):
        text_center = self.button_text.get_rect(center=self.button_rect.center)
        pg.draw.rect(surface,self.button_colors[self.button_states[self.button_state]],self.button_rect)
        pg.draw.rect(surface,self.button_border_color,self.button_rect,3)
        surface.blit(self.button_text,text_center)
if __name__ == "__main__":
    screen = pg.display.set_mode((500,500))
    button = button_creator((0,0),(50,50),(255,0,0),(130,0,0),(100,0,0),"Alpha +",(0,0,0),"Hello")
    while True:
        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                break
        mouse_pos = pg.mouse.get_pos()
        screen.fill((130,130,130))
        button.processing(mouse_pos)
        button.render(screen)
        pg.display.update()