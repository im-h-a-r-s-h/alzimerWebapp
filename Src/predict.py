import sys
import json
import os
import torch
from PIL import Image
from torchvision import transforms
from efficientnet_pytorch import EfficientNet

# Load the model
MODEL_PATH = os.path.join('Src', 'alzheimer_efficientnet_model.pth')

try:
    model = EfficientNet.from_pretrained('efficientnet-b0', num_classes=4)
    model.load_state_dict(torch.load(MODEL_PATH, map_location=torch.device('cpu')))
    model.eval()
except FileNotFoundError:
    print(json.dumps({"error": f"Model file not found at {MODEL_PATH}"}))
    sys.exit(1)

# Preprocess image
def preprocess(image):
    transform = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop(224),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])
    image = transform(image)
    image = image.unsqueeze(0)
    return image

# Predict
def predict(image):
    with torch.no_grad():
        output = model(image)
        _, predicted = torch.max(output, 1)
    return predicted.item()

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(json.dumps({"error": "Usage: python predict.py <image_path>"}))
        sys.exit(1)

    image_path = sys.argv[1]
    try:
        image = Image.open(image_path).convert('RGB')
        preprocessed_image = preprocess(image)
        label_index = predict(preprocessed_image)
        labels = ['mild Alzheimer\'s Disease', 'moderate Alzheimer\'s Disease', 'non-demented', 'very mild Alzheimer\'s Disease']
        if label_index in range(len(labels)):
            print(json.dumps({"prediction": labels[label_index]}))
        else:
            print(json.dumps({"error": "Invalid prediction index"}))
    except Exception as e:
        print(json.dumps({"error": str(e)}))
