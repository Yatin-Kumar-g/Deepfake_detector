# DeepGuard AI Deepfake Detector - Setup Instructions

## Problem Summary
The HTML file was making requests to `/analyze` endpoint, but there was no backend server running. This caused the "Analysis failed. Please try again." error.

## Solution
I've created a Flask backend server that handles the image/video analysis requests.

## Setup Steps

### 1. Install Python Dependencies
Open PowerShell in this directory and run:
```powershell
pip install -r requirements.txt
```

### 2. Start the Backend Server
```powershell
python app.py
```

You should see output like:
```
Starting DeepGuard AI Backend Server...
Open http://127.0.0.1:5000 in your browser
```

### 3. Run the Frontend
Keep the backend running, then in a new terminal, start a local web server:
```powershell
# Option A: Using Python's built-in server
cd 'e:\Downloads\Deepfake detector'
python -m http.server 5500

# Option B: Using Node.js (if installed)
npx http-server -p 5500

# Option C: Using VS Code Live Server extension
# Right-click on deepfake.html and select "Open with Live Server"
```

### 4. Access the Application
Open your browser and navigate to:
```
http://127.0.0.1:5500/deepfake.html
```

## How It Works

1. **Frontend** (deepfake.html running on port 5500):
   - User uploads image/video
   - Sends POST request to backend's `/analyze` endpoint

2. **Backend** (app.py running on port 5000):
   - Receives file upload
   - Extracts frames from video or reads image
   - Performs deepfake analysis
   - Returns results as JSON

3. **Results Display**:
   - Shows prediction (REAL/FAKE)
   - Displays confidence percentage
   - Shows frames analyzed
   - Displays probability score

## Important Notes

- The backend currently uses **simulated analysis** (mock predictions)
- For production, integrate actual MesoNet or other deepfake detection models
- Maximum file size: 50MB
- Supported formats:
  - Images: JPG, PNG, GIF, WebP
  - Videos: MP4, AVI, MOV, WebM

## Troubleshooting

**Error: "Connection refused"**
- Make sure `python app.py` is running in the background
- Check that port 5000 is not in use by another application

**Error: "Module not found"**
- Make sure you ran `pip install -r requirements.txt`
- Try: `pip install --upgrade pip`

**Error: "Permission denied"**
- Run PowerShell as Administrator
- Or use: `python -m pip install -r requirements.txt`

## File Structure
```
Deepfake detector/
├── deepfake.html          # Frontend UI
├── app.py                 # Backend Flask server
├── requirements.txt       # Python dependencies
├── README.md              # This file
└── uploads/               # Temporary upload folder (auto-created)
```
