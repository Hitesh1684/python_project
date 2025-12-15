import cv2
import requests
import time

ESP_IP = "http://10.144.179.230"

recognizer = cv2.face.LBPHFaceRecognizer_create()
recognizer.read("face_model.yml")

face_detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
cam = cv2.VideoCapture(0)

AUTHORIZED_ID = 1
COOLDOWN = 5
last_action = 0

while True:
    ret, frame = cam.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_detector.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        face = gray[y:y+h, x:x+w]
        id_, conf = recognizer.predict(face)

        if id_ == AUTHORIZED_ID and conf < 80:
            label = "Authorized"
            color = (0, 255, 0)

            if time.time() - last_action > COOLDOWN:
                print(" Face recognized → Unlocking door (Green LED ON)")
                try:
                    requests.get(f"{ESP_IP}/unlock", timeout=12)
                except Exception as e:
                    print("Error sending unlock:", e)
                last_action = time.time()

        else:
            label = "Unknown"
            color = (0, 0, 255)

            if time.time() - last_action > 1:
                try:
                    requests.get(f"{ESP_IP}/lock", timeout=12)
                except:
                    pass

        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)
        cv2.putText(frame, label, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, color, 2)

    cv2.imshow("Smart Face Recognition Door Lock", frame)
    if cv2.waitKey(1) == 27:
        break

cam.release()
cv2.destroyAllWindows()