import cv2
import numpy as np
from fastapi import FastAPI, File, UploadFile
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Charger le modèle SSD
config_file = 'ssd_mobilenet_v3_large_coco_2020_01_14.pbtxt'
frozen_model = 'frozen_inference_graph.pb'

model = cv2.dnn_DetectionModel(frozen_model, config_file)

# Charger les labels
classLabels = []
with open('labels.txt', 'rt') as f:
    classLabels = f.read().rstrip('\n').split('\n')

# Paramètres du modèle
model.setInputSize(320, 320)
model.setInputScale(1.0 / 127.5)
model.setInputMean((127.5, 127.5, 127.5))
model.setInputSwapRB(True)

# Endpoint pour la détection
@app.post("/detect/")
async def detect_objects(file: UploadFile = File(...)):
    contents = await file.read()
    np_arr = np.frombuffer(contents, np.uint8)
    img = cv2.imdecode(np_arr, cv2.IMREAD_COLOR)

    if img is None:
        return {"error": "Cannot read image. Please upload a valid image."}

    classIndex, confidence, bbox = model.detect(img, confThreshold=0.5)

    font = cv2.FONT_HERSHEY_SIMPLEX
    fontScale = 3       # texte très grand
    thickness = 6       # texte épais
    text_color = (0, 0, 0)  # noir

    for classInd, conf, boxes in zip(classIndex.flatten(), confidence.flatten(), bbox):
        # rectangle autour de l'objet
        cv2.rectangle(img, boxes, (255, 0, 0), 3)

        # texte
        text = f"{classLabels[classInd-1]}: {conf*100:.1f}%"

        # obtenir la taille du texte
        (text_width, text_height), baseline = cv2.getTextSize(text, font, fontScale, thickness)

        # coordonnées du rectangle semi-transparent
        x, y = boxes[0] + 10, boxes[1] + 50
        overlay = img.copy()
        cv2.rectangle(
            overlay,
            (x - 5, y - text_height - 5),
            (x + text_width + 5, y + baseline + 5),
            (255, 255, 255),
            thickness=-1  # rempli
        )

        # fusionner avec transparence
        alpha = 0.7  # transparence
        cv2.addWeighted(overlay, alpha, img, 1 - alpha, 0, img)

        # mettre le texte dessus
        cv2.putText(
            img,
            text,
            (x, y),
            font,
            fontScale,
            text_color,
            thickness,
            lineType=cv2.LINE_AA
        )

    result_path = f"result_{file.filename}"
    cv2.imwrite(result_path, img)
    return FileResponse(result_path)

# CORS pour React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
