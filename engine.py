from FSM import FSM  # Diubah dari ChatFSM menjadi FSM

class ChatEngine:

    def __init__(self):
        self.bot = FSM()  # Memanggil class FSM

    def reply(self, message):
        return self.bot.process(message)