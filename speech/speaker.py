import pyttsx3


class Speaker:

    def __init__(self):

        self.engine = None


    def speak(self, text):

        engine = pyttsx3.init()

        engine.say(text)

        engine.runAndWait()

        engine.stop()