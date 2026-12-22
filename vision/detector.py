from ultralytics import YOLO
import cv2
import threading


class CurrencyDetector:

    def __init__(self):

        self.model = YOLO("models/best.pt")

        self.tracked_notes = {}

        self.candidate_notes = {}

        self.running = True

        self.stream_session = 0

        self.lock = threading.Lock()
    
    def stop(self):

        with self.lock:

            self.running = False

            self.stream_session += 1

        self.tracked_notes.clear()

        self.candidate_notes.clear()


    def get_total(self):

        return sum(self.tracked_notes.values())


    def process_results(self, results):

        boxes = results[0].boxes


        if boxes.id is not None:

            ids = boxes.id.cpu().numpy()

            classes = boxes.cls.cpu().numpy()


            for track_id, cls in zip(ids, classes):

                track_id = int(track_id)


                note_name = self.model.names[
                    int(cls)
                ]


                value = int(
                    ''.join(
                        filter(
                            str.isdigit,
                            note_name
                        )
                    )
                )


                if track_id not in self.candidate_notes:

                    self.candidate_notes[track_id] = {
                        "value": value,
                        "frames": 1
                    }

                else:

                    self.candidate_notes[
                        track_id
                    ]["frames"] += 1



                if (
                    self.candidate_notes[track_id]["frames"]
                    >= 10
                ):

                    self.tracked_notes[
                        track_id
                    ] = value



    def start(self):

        cap = cv2.VideoCapture(0)


        while True:

            success, frame = cap.read()


            if not success:
                break


            results = self.model.track(
                frame,
                persist=True,
                tracker="bytetrack.yaml",
                device=0,
                conf=0.6,
                verbose=False
            )


            self.process_results(results)


            output = results[0].plot()


            cv2.putText(
                output,
                f"Notes Detected: {len(self.tracked_notes)}",
                (30, 50),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                (0, 255, 0),
                2
            )


            cv2.imshow(
                "AI Currency Counter",
                output
            )


            if cv2.waitKey(1) == ord("q"):
                break


        cap.release()

        cv2.destroyAllWindows()



    def stream(self):

        with self.lock:

            self.stream_session += 1

            session_id = self.stream_session

            self.running = True

        cap = cv2.VideoCapture(0)


        try:

            while True:

                with self.lock:

                    should_run = (
                        self.running
                        and session_id == self.stream_session
                    )


                if not should_run:

                    break

                success, frame = cap.read()


                if not success:
                    break


                results = self.model.track(
                    frame,
                    persist=True,
                    tracker="bytetrack.yaml",
                    device=0,
                    conf=0.6,
                    verbose=False
                )


                self.process_results(results)


                output = results[0].plot()


                cv2.putText(
                    output,
                    f"Notes Detected: {len(self.tracked_notes)}",
                    (30, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    1,
                    (0,255,0),
                    2
                )


                ret, buffer = cv2.imencode(
                    ".jpg",
                    output
                )


                frame_bytes = buffer.tobytes()


                yield (
                    b"--frame\r\n"
                    b"Content-Type: image/jpeg\r\n\r\n"
                    +
                    frame_bytes
                    +
                    b"\r\n"
                )


        finally:

            print("Camera released")

            cap.release()

            with self.lock:

                if session_id == self.stream_session:

                    self.running = False
