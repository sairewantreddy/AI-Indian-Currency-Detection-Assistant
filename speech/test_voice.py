from speech.listener import SpeechListener


mic = SpeechListener()


while True:

    command = mic.listen()


    if "count" in command:

        print(
            "START CAMERA"
        )


    elif "total" in command:

        print(
            "SHOW AMOUNT"
        )


    elif "quit" in command:

        print(
            "EXIT"
        )

        break