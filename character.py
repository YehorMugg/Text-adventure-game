class Character():
    def __init__(self, charName, charDescription):
        self.name = charName
        self.description = charDescription
        self.conversation = None

    def describe(self):
        print(self.name + " is here!")
        print(self.description)
    
    def setConversation(self, conversation):
        self.conversation = conversation
    
    def talk(self):
        if self.conversation is not None:
            print("[" + self.name + " says]: " + self.conversation)
        else:
            print(self.name + " doesn't want to talk to you")
