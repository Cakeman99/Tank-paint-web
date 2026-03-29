import pygame as pg
from tkinter import simpledialog,filedialog
class button_fuctions:
    def __init__(self,surface:pg.SurfaceType)->None:
        self.screen = surface
        self.colors = {"red":[255,0,0,255],
                       "blue":[0,0,255,255],
                       "green":[0,255,0,255],
                       "white":[255,255,255,255],
                       "black":[0,0,0,255]}
    def save_image(self):
        imageName = simpledialog.askstring(title="Save",prompt="What would like to save your picture as?")
        folder = filedialog.askdirectory()
        return f"{folder}\\{imageName}.png"
    def processes(self,button_key:str):
        if button_key == "SAVE":
            pg.image.save(self.screen,self.save_image())
        elif button_key =="RED":
            return self.colors["red"]
        elif button_key =="GREEN":
            return self.colors["green"]
        elif button_key =="BLUE":
            return self.colors["blue"]
        elif button_key =="WHITE":
            return self.colors["white"]
        elif button_key =="BLACK":
            return self.colors["black"]
#-----------------------------------------------------------------------
        elif button_key =="RED+":
            return 0.5
        elif button_key =="GREEN+":
            return 0.5
        elif button_key =="BLUE+":
            return 0.5
        elif button_key =="ALPHA+":
            return 0.5
#-----------------------------------------------------------------------
        elif button_key =="RED-":
            return -0.5
        elif button_key =="GREEN-":
            return -0.5
        elif button_key =="BLUE-":
            return -0.5
        elif button_key =="ALPHA-":
            return -0.5