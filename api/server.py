from fastapi import FastAPI
from fastapi.responses import StreamingResponse
from fastapi.middleware.cors import CORSMiddleware


import threading


from vision.detector import CurrencyDetector
from speech.listener import SpeechListener
from speech.speaker import Speaker



app = FastAPI()



app.add_middleware(

    CORSMiddleware,

    allow_origins=["*"],

    allow_methods=["*"],

    allow_headers=["*"]

)




# AI MODULES

detector = CurrencyDetector()

listener = SpeechListener()

speaker = Speaker()




# STATE MEMORY

listening = False

latest_command = "---"

status = "Ready"

total_amount = "---"

voice_thread = None

voice_session = 0





def voice_loop(session_id):


    global listening

    global latest_command

    global status

    global total_amount



    listening = True


    status = "Listening..."



    while listening and session_id == voice_session:



        command = listener.listen()



        if not listening or session_id != voice_session:

            break



        latest_command = command



        print(

            "COMMAND:",

            command

        )




        if (

            "count" in command

            or "start" in command

            or "camera" in command

        ):


            status = "Detecting notes"




        elif (

            "add" in command

            or "total" in command

            or "amount" in command

        ):



            total_amount = detector.get_total()



            response = (

                f"The total amount is {total_amount} rupees"

            )



            speaker.speak(

                response

            )



            status = "Calculation complete"





        elif (

            "quit" in command

            or "exit" in command

            or "close" in command

            or "stop" in command

        ):



            detector.stop()



            listening = False



            status = "Stopped"



            break





# START LISTENING BUTTON


@app.get("/listen")

def start_listening():


    global voice_thread

    global listening

    global voice_session



    if not listening:


        voice_session += 1


        voice_thread = threading.Thread(

            target=voice_loop,

            args=(voice_session,),

            daemon=True

        )



        voice_thread.start()



    return {


        "status":"Voice assistant started"


    }






# RESET ASSISTANT, CAMERA, MIC, AND TOTAL


@app.post("/reset")

def reset_assistant():


    global listening

    global voice_session

    global latest_command

    global status

    global total_amount

    global voice_thread



    listening = False

    voice_session += 1

    latest_command = "---"

    status = "Ready"

    total_amount = "---"

    voice_thread = None

    detector.stop()



    return {

        "listening": listening,

        "command": latest_command,

        "status": status,

        "total": total_amount

    }




# CAMERA STREAM


@app.get("/video")

def video():



    return StreamingResponse(

        detector.stream(),

        media_type=

        "multipart/x-mixed-replace; boundary=frame"

    )






# SEND STATE TO REACT


@app.get("/state")

def state():



    return {


        "listening": listening,


        "command": latest_command,


        "status": status,


        "total": total_amount


    }






# DEBUG


@app.get("/")

def home():



    return {


        "status":"Backend running"


    }
