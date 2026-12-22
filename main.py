import threading
import time

from vision.detector import CurrencyDetector
from speech.listener import SpeechListener
from speech.speaker import Speaker

speaker = Speaker()

detector = CurrencyDetector()
mic = SpeechListener()


latest_command = ""

camera_thread = None
running = True



def camera_worker():

    detector.start()



def audio_worker():

    global latest_command
    global running


    while running:

        command = mic.listen()


        # only update real commands
        if command != "":

            latest_command = command



def start_camera():

    global camera_thread


    if (
        camera_thread is None
        or
        not camera_thread.is_alive()
    ):

        camera_thread = threading.Thread(
                        target=camera_worker,
                        daemon=True
                    )


        camera_thread.start()



# Start microphone immediately

audio_thread = threading.Thread(
    target=audio_worker,
    daemon=True
)

audio_thread.start()



print(
    "Assistant Started"
)


while running:


    if (
        "count" in latest_command
        or
        "start" in latest_command
        or
        "go" in latest_command
    ):

        print(
            "Starting camera"
        )


        start_camera()


        latest_command = ""



    elif (
        "add" in latest_command
        or
        "total" in latest_command
        or
        "amount" in latest_command
    ):


        total = detector.get_total()


        answer = f"The total amount is {total} rupees"

        print(answer)

        speaker.speak(answer)


        latest_command = ""



    elif ("quit" in latest_command or "close" in latest_command or "exit" in latest_command or "done" in latest_command):
        print("Closing")
        running=False



    time.sleep(0.1)