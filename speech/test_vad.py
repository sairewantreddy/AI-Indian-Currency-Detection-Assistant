from speech.listener import SpeechListener


mic = SpeechListener()


while True:


    text = mic.listen()


    print(
        text
    )



    if ("quit" in text
        or "close" in text):
        print("Quitting")
        break