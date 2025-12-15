import cv2
import os
import numpy as np

faces_path = "faces"
recognizer = cv2.face.LBPHFaceRecognizer_create()

image_paths = [os.path.join(faces_path, f) for f in os.listdir(faces_path)]
face_samples = []
ids = []

for image_path in image_paths:
    gray = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)
    id = int(os.path.split(image_path)[-1].split(".")[1])
    face_samples.append(gray)
    ids.append(id)

recognizer.train(face_samples, np.array(ids))
recognizer.write("face_model.yml")
print("Training Complete. Model saved as face_model.yml")
