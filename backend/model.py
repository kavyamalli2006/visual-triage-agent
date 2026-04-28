import torch
import torchvision.transforms as transforms
from PIL import Image

# Dummy pretrained model (replace with fine-tuned model)
model = torch.hub.load('pytorch/vision:v0.10.0', 'resnet18', pretrained=True)
model.eval()

labels = [
    "fire", "flood", "accident", "injury", "earthquake",
    "normal", "collapsed_building"
]

transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor()
])

def predict(image: Image.Image):
    img = transform(image).unsqueeze(0)
    with torch.no_grad():
        outputs = model(img)
        _, predicted = torch.max(outputs, 1)

    label = labels[predicted.item() % len(labels)]
    severity = get_severity(label)

    return {
        "label": label,
        "severity": severity,
        "action": suggest_action(label, severity)
    }


def get_severity(label):
    if label in ["fire", "collapsed_building"]:
        return "Critical"
    elif label in ["flood", "accident"]:
        return "High"
    elif label == "injury":
        return "Medium"
    return "Low"


def suggest_action(label, severity):
    return {
        "Critical": "Dispatch emergency response immediately",
        "High": "Alert authorities and nearby hospitals",
        "Medium": "Provide first aid guidance",
        "Low": "Monitor situation"
    }[severity]