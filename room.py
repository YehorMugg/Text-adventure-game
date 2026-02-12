class Room():
    def __init__(self, roomName):
        self.name = roomName
        self.descripion = None
        self.linkedRooms = {}
    
    def setDescription(self, description):
        self.description = description

    def getDescription(self):
        print(self.description)
    
    def linkRoom(self, roomToLink, direction):
        self.linkedRooms[direction] = roomToLink
    
    def getName(self):
        return self.name
    
    def getDetails(self):
        print("You are in the " + self.getName())
        print ("It is " + str(self.getDescription()))
        for direction in self.linkedRooms:
            room = self.linkedRooms[direction]
            print ("The " + room.getName() + "is to the " + direction)
    
    def move(self, direction):
        if direction in self.linkedRooms:
            return self.linkedRooms[direction]
        else:
            print("You can't go that way ")
            return self

    