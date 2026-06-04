import os #for interacting with os
os.environ["PYGAME_HIDE_SUPPORT_PROMPT"] = "hide"
import pygame
import requests
from tkinter import filedialog, Tk, Menu, Listbox, Button, Frame, PhotoImage, END



def main():
    pygame.init() #intialise mixer
    
    # Initialize the Tkinter window
    app = Tk()
    app.title('Music Player with Tkinter and Pygame in Python')
    app.geometry("500x300")
    app.config(menu=Menu(app)) #add a menu
    app.mainloop() #open the window

    folder = "music"

    if not os.path.isdir(folder): #if folder does not exist
        os.makedirs(folder) #create folder
    '''
    parts = [file for file in os.listdir(folder) if file.endswith(".mp3")] #extract all mp3 files

    #create seperate channels and play the music on each one seperately
    channel1 = pygame.mixer.Channel(0)
    channel2 = pygame.mixer.Channel(1)

    #create seperate sound objects
    sound1 = pygame.mixer.Sound(folder+"/"+parts[0])
    sound2 = pygame.mixer.Sound(folder+"/"+parts[1])

    #play them
    channel1.play(sound1)
    channel2.play(sound2)
    '''
    for i, file_name in enumerate(os.listdir(folder)):
        if(file_name.endswith(".mp3")):
            sound = pygame.mixer.Sound(folder+"/"+file_name)
            sound.set_volume(0.1)
            pygame.mixer.Channel(i).play(sound)
    
    
    clock = pygame.time.Clock()
    clock.tick(10)
    while True:
        pygame.event.poll()
        clock.tick(10)
    


os.environ['PYGAME_DETECT_AVX2'] = '1'
if __name__ == "__main__":
    main() 