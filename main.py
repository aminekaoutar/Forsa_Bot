import this
import PIL
import pyautogui as pt
from time import sleep
import pyperclip
import random
import arabic_reshaper
import os
import wmi
import nltk
from nltk.stem.lancaster import LancasterStemmer
stemer=LancasterStemmer()
import tensorflow
import numpy
import tflearn
import json
from PIL import ImageGrab

from bidi.algorithm import get_display


i = 0
def delete():
        position=pt.locateOnScreen("whatsapp/X.png",confidence=.7)
        if position is not None:
            pt.moveTo(position)
            pt.click()


def check():
    pt.moveTo(x+50,y -35,duration=.5)
    while True:
        try:
            position=pt.locateOnScreen("whatsapp/not.png",confidence=.7)

            if position is not None:
                 pt.moveTo(position)
                 pt.moveRel(-100,0)
                 pt.click()
                 sleep(1)
                 get_message()
                 post_respon(wtsp_message)
            else:
                 get_message()
                 post_respon(wtsp_message)
            
            break
        except Exception as ms :
            print(ms )

def start():
    os.startfile(r'C:\ProgramData\DELL\WhatsApp\WhatsApp.exe')
    f = wmi.WMI()
    
    for process in f.Win32_Process():
        if "WhatsApp.exe" == process.Name:
            print("Application is Running")

            break
    

start()
sleep(5)

position1=pt.locateOnScreen("whatsapp/not.png",confidence=.5)
x=position1[0]
y=position1[1]
def post_respon(message):
        global x,y
        position1=pt.locateOnScreen("whatsapp/ah.png",confidence=.7)
        x=position1[0]
        y=position1[1] 
        pt.moveTo(x+200,y+20,duration=.5)
        pt.click()
        pt.typewrite(message,interval=.01)
        pt.typewrite("\n",interval=.01)
def get_message():
    global x,y
    global wtsp_message
    position=pt.locateOnScreen("whatsapp/ah.png",confidence=.5)
    x=position[0]
    y=position[1]
    pt.moveTo(x,y,duration=.05)
    pt.moveTo(x+80,y-58,duration=.05)
    sleep(1)
    color = ImageGrab.grab().load()[x+80,y-50]
    print(color)
    if(color == (255,255,255)):
        pt.tripleClick()
        sleep(1)
        pt.rightClick()
        pt.moveRel(13,18)
        pt.click()
        wtsp_message=pyperclip.paste()
        reshaped_text = arabic_reshaper.reshape(wtsp_message)   
        bidi_text = get_display(reshaped_text)
        pt.click()
        print(bidi_text)
        return wtsp_message


def new__response(message):
    words = []
    labels = []
    docs = []

    with open("intents.json") as file:
	    sourcedata=json.data(file)
    
   
    for intent in sourcedata["intents"]:
	    for pattern in intent["patterns"]:
	        wrds=nltk.word_tokenize(pattern)
            words.extend(wrds)
            docs.append(pattern)
    if intent["tag"] not in labels:
	    labels.append(intent["tag"])


while True:
    check()
    sleep(5)







