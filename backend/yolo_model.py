from ultralytics import YOLO
from PIL import Image
import numpy as np

# Load pretrained YOLOv8 model
model = YOLO("yolov8n.pt")  # use yolov8s.pt or custom model for better accuracy

# Define crisis-relevant classes
CRISIS_MAP = {
    "person": "injury_possible",
    "fire": "fire",
    "smoke": "fire",
    "car": "accident",
    "truck": "accident",
    "bus": "accident",
    "bicycle": "accident",
    "motorbike": "accident"
}

def analyze_image(image: Image.Image):
    results = model(image)

    detections = []
    labels_found = []

    for r in results:
        for box in r.boxes:
            cls_id = int(box.cls[0])
            label = model.names[cls_id]
            conf = float(box.conf[0])

            detections.append({
                "label": label,
                "confidence": conf
            })

            if label in CRISIS_MAP:
                labels_found.append(CRISIS_MAP[label])

    crisis_type = determine_crisis(labels_found)
    severity = determine_severity(labels_found, detections)

    return {
        "crisis_type": crisis_type,
        "severity": severity,
        "detections": detections,
        "action": suggest_action(severity)
    }


def determine_crisis(labels):
    if "fire" in labels:
        return "Fire حادث"
    if "accident" in labels:
        return "Road Accident"
    if "injury_possible" in labels:
        return "Possible Injury"
    return "Unknown / Normal"


def determine_severity(labels, detections):
    count = len(detections)

    if "fire" in labels:
        return "Critical"
    if count > 10:
        return "High"
    if count > 5:
        return "Medium"
    return "Low"


def suggest_action(severity):
    return {
        "Critical": "🚒 Dispatch fire/emergency units immediately",
        "High": "🚑 Alert hospitals and responders",
        "Medium": "🧑‍⚕️ Send first aid assistance",
        "Low": "👀 Monitor situation"
    }[severity]