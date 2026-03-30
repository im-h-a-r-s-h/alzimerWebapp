# 🧠 Alzheimer's Disease Detector — Web Application

A comprehensive deep learning-based web application for detecting and classifying Alzheimer's disease stages using MRI brain scan images. The system combines a **Python deep learning backend** with a **Node.js + Express web server** for real-time disease classification.

---

## ✅ Features Implemented

### 🤖 Deep Learning Backend (Python)
- EfficientNet-B0 neural network for accurate disease classification
- Real-time MRI image preprocessing and normalization
- Support for four Alzheimer's disease stages classification
- Optimized for CPU inference (no GPU required)
- REST API integration with the web server

### 💻 Web Frontend
- Clean, user-friendly interface for image upload and analysis
- Real-time prediction results with confidence scores
- Disease stage visualization and recommendations
- Responsive design for desktop and mobile devices
- Interactive image preview before analysis

## ⚙️ Setup Instructions

### 🧩 Prerequisites
- **Python 3.8+**
- **Node.js 14+** (with npm)
- **pip** (Python package manager)
- **Git** (for version control)

---

### 🚀 Installation

#### Step 1: Clone and Navigate to Project
```bash
cd Alzimer_wep
```

#### Step 2: Set Up Python Virtual Environment
```bash
python -m venv venv
# On Windows:
venv\Scripts\activate
# On macOS/Linux:
source venv/bin/activate
```

#### Step 3: Install Python Dependencies
```bash
pip install -r requirements.txt
```

#### Step 4: Install Node.js Dependencies (if using Express)
```bash
npm install
```

#### Step 5: Ensure Model File Exists
- Place your trained model at: `Src/alzheimer_efficientnet_model.pth`
- The model should be trained with 4 output classes:
  1. Non-demented
  2. Very Mild Alzheimer's
  3. Mild Alzheimer's
  4. Moderate Alzheimer's

#### Step 6: Run the Web Server
```bash
node AlzheimerWebApp/server.js
# or
npm start
```

#### Step 7: Access the Application
Open your browser at: **http://localhost:3000** (or your configured port)

---

## 📋 Project Architecture

### 🧬 Backend Flow
```
User Upload Image
    ↓
Node.js API Receives Image
    ↓
Python Script Preprocessing (Resize, Normalize)
    ↓
EfficientNet Model Inference
    ↓
Classification Result (Disease Stage)
    ↓
JSON Response to Frontend
```

### 🎨 Frontend Flow
```
User Interface (HTML/CSS/JS)
    ↓
Image Selection & Preview
    ↓
API Request to Backend
    ↓
Real-time Analysis
    ↓
Display Results & Recommendations
```

---

## 📁 Project Structure
```
Alzimer_wep/
├── AlzheimerWebApp/          # Express.js Web Server
│   ├── controllers/          # API Controllers
│   ├── routes/               # API Routes
│   ├── public/               # Frontend (HTML/CSS/JS)
│   │   ├── index.html       # Main UI
│   │   └── js/
│   │       └── main.js      # Frontend Logic
│   └── utils/                # Utility Functions
│       └── runPython.js      # Python Script Runner
├── Src/                      # Python Backend
│   ├── predict.py            # Main Prediction Script
│   └── alzheimer_efficientnet_model.pth  # Trained Model
├── Models/                   # Model Training/Documentation
├── notebooks/                # Jupyter Notebooks (Training & Analysis)
├── Visualizations/           # Results & Visualizations
├── requirements.txt          # Python Dependencies
├── package.json              # Node.js Dependencies
└── README.md                 # Project Documentation
```

---

## 🧠 Model Details

### Architecture
- **Neural Network**: EfficientNet-B0
- **Input Size**: 224×224 RGB images
- **Output Classes**: 4 (Non-demented, Very Mild, Mild, Moderate)
- **Training Framework**: PyTorch

### Image Preprocessing
The model expects images preprocessed with:
- **Resize**: 256×256
- **Center Crop**: 224×224
- **Normalization**: ImageNet standard (mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])

### Supported Input Formats
- JPEG (`.jpg`, `.jpeg`)
- PNG (`.png`)
- BMP (`.bmp`)
- TIFF (`.tiff`)

---

## 🔧 API Endpoints

### POST /api/predict
Upload an MRI image for Alzheimer's disease prediction.

**Request:**
```bash
curl -X POST -F "image=@brain_scan.jpg" http://localhost:3000/api/predict
```

**Response:**
```json
{
  "prediction": "mild Alzheimer's Disease",
  "confidence": 0.95,
  "alternative_predictions": [
    "moderate Alzheimer's Disease",
    "very mild Alzheimer's Disease"
  ]
}
```

### Error Response:
```json
{
  "error": "Model file not found at Src/alzheimer_efficientnet_model.pth"
}
```

---

## 📊 Tech Stack
- **Backend**: Python 3.8+
- **Deep Learning**: PyTorch, TorchVision, EfficientNet
- **Web Framework**: Node.js, Express.js
- **Image Processing**: Pillow (PIL)
- **Frontend**: HTML5, CSS3, JavaScript
- **Database** (Optional): MongoDB, PostgreSQL

---

## 🧪 Usage Examples

### Test with Python Directly
```bash
python Src/predict.py path/to/mri_image.jpg
```

Expected output:
```json
{
  "prediction": "non-demented"
}
```

### Web Interface
1. Open http://localhost:3000
2. Click "Upload Image"
3. Select an MRI brain scan image
4. View real-time analysis results
5. Get recommendations based on classification

---

## ✨ Future Improvements
- Add **batch processing** for multiple images
- Implement **explainable AI (XAI)** for model interpretability
- Include **heatmap visualization** of brain regions
- Add **historical tracking** of patient scan results
- Integrate **medical professional dashboard**
- Support for **3D MRI volume analysis**
- Implement **confidence threshold alerts**
- Add **multi-model ensemble** for better accuracy

---

## ⚠️ Disclaimer

**This application is for research and educational purposes only.** It should not be used as a substitute for professional medical diagnosis. Always consult with a qualified healthcare provider for medical decisions.

---

## 📚 References
- [EfficientNet Paper](https://arxiv.org/abs/1905.11946)
- [PyTorch Documentation](https://pytorch.org/docs/)
- [Alzheimer's Association](https://www.alz.org/)

---

## 👨‍💻 Author
**Harsh Gupta**  
📧 [2k22.cse.2213543@gmail.com](mailto:2k22.cse.2213543@gmail.com)  
