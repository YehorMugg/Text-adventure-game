commands = ["north", "south", "west", "east", "help"]

command = input (">").lower()
if command in ["north", "south", "west", "east"]:
    currentRoom = currentRoom.move(command)
else:
    print("There is nobody here to taalk to")

import character
from room import Room 
from item import *
from character import *

from character import Character

dave = Character("Dave", "A smelly zombie")
zaraa = Character("Zara with a little bit of a stutter", "A friendly skeleton")
vlad = Character("Vlad", "A scary vampire")

dave = Character("Dave", "A smelly zombie")
dave.describe()
dave.setConversation("What's up dude ")
dave.talk()

kitchen = Room("kitchen")
dining = Room ("dining")
ballroom = Room("ballroom")
bath = Room("bathroom")

kitchen = Room("The kitchen")
kitchen.setDescription("A dank and dirty room bussing with flies")

dining = Room("Dinning Hall")
dining.setDescription("Very clean, bright room with pretty furniture ")

ballroom = Room("The Ball Room")
ballroom.setDescription("Huge open-spaced room with yellow curtains and a stage in the middle ")

bath = Room("The bathroom")
bath.setDescription("Neat, yet disgusting place ")


knife = Item("The Knife")
knife.setDescription("Sharp, pointy knife with a wooden handle")

apple = Item("Apple")
apple.setDescription("Fresh, sour green apple")

pillow = Item("Pillow")
pillow.setDescription("soft, white pillow")

brick = Item("Brick")
brick.setDescription("Heavy, red brick")


kitchen.linkRoom(kitchen, "south")
dining.linkRoom(dining, "north")
dining.linkRoom(dining, "west")
ballroom.linkRoom(ballroom, "east")
bath.linkRoom(bath, "west")

currentRoom = kitchen

dining.setCharacter(dave)
ballroom.setCharacter(zaraa)
bath.setCharacter(vlad)

while True:
    print ("\n")
    currentRoom.getDetails()
    command = input (">").lower()
    currentRoom = currentRoom.move(command)

    command = input (">").lower()
    if command in ["north", "south", "west", "east"]:
        currentRoom = currentRoom.move(command)
    else:
        print("You have altered an invalid command")
        print("These are the commands you can use ")
        for c in commands:
            print(c)


