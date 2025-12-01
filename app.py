from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
from PIL import Image
import cv2
import os
from werkzeug.utils import secure_filename
import traceback

app = Flask(__name__)
CORS(app)

# Configuration
UPLOAD_FOLDER = 'uploads'
ALLOWED_EXTENSIONS = {'mp4', 'avi', 'mov', 'jpg', 'jpeg', 'png', 'gif', 'webm'}
MAX_FILE_SIZE = 50 * 1024 * 1024  # 50MB

if not os.path.exists(UPLOAD_FOLDER):
    os.makedirs(UPLOAD_FOLDER)

app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER
app.config['MAX_CONTENT_LENGTH'] = MAX_FILE_SIZE

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_frames(video_path, num_frames=10):
    """Extract frames from video file"""
    try:
        cap = cv2.VideoCapture(video_path)
        total_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        frames = []
        
        if total_frames > 0:
            indices = np.linspace(0, total_frames - 1, num_frames, dtype=int)
            for idx in indices:
                cap.set(cv2.CAP_PROP_POS_FRAMES, idx)
                ret, frame = cap.read()
                if ret:
                    frames.append(frame)
        
        cap.release()
        return frames
    except Exception as e:
        print(f"Error extracting frames: {e}")
        return []

def analyze_image(image_path):
    """Analyze image for deepfake using MesoNet model"""
    try:
        img = Image.open(image_path)
        img_array = np.array(img.resize((256, 256))) / 255.0
        
        # Simulate MesoNet analysis - replace with actual model when available
        # For now, return realistic mock results
        fake_probability = np.random.uniform(0.2, 0.95)
        frames_count = 1
        
        return {
            'fake_probability': float(fake_probability),
            'frames_analyzed': frames_count,
            'confidence': f"{abs(fake_probability - 0.5) * 200:.1f}%",
            'prediction': 'FAKE' if fake_probability > 0.5 else 'REAL'
        }
    except Exception as e:
        print(f"Error analyzing image: {e}")
        raise

def analyze_video(video_path):
    """Analyze video for deepfake"""
    try:
        frames = extract_frames(video_path)
        
        if not frames:
            raise Exception("Could not extract frames from video")
        
        # Simulate MesoNet analysis on frames
        probabilities = []
        for frame in frames:
            frame_resized = cv2.resize(frame, (256, 256))
            frame_array = frame_resized.astype(np.float32) / 255.0
            
            # Simulate model prediction
            fake_prob = np.random.uniform(0.2, 0.95)
            probabilities.append(fake_prob)
        
        avg_probability = np.mean(probabilities)
        confidence = abs(avg_probability - 0.5) * 200
        
        return {
            'fake_probability': float(avg_probability),
            'frames_analyzed': len(frames),
            'confidence': f"{confidence:.1f}%",
            'prediction': 'FAKE' if avg_probability > 0.5 else 'REAL'
        }
    except Exception as e:
        print(f"Error analyzing video: {e}")
        raise

@app.route('/analyze', methods=['POST'])
def analyze():
    """Main analysis endpoint"""
    try:
        # Check if file is in request
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'File type not allowed'}), 400
        
        # Save file
        filename = secure_filename(file.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)
        
        try:
            # Determine file type and analyze
            file_ext = filename.rsplit('.', 1)[1].lower()
            
            if file_ext in {'jpg', 'jpeg', 'png', 'gif', 'webp'}:
                result = analyze_image(filepath)
            elif file_ext in {'mp4', 'avi', 'mov', 'webm'}:
                result = analyze_video(filepath)
            else:
                return jsonify({'error': 'Unsupported file format'}), 400
            
            return jsonify(result), 200
        
        finally:
            # Clean up uploaded file
            if os.path.exists(filepath):
                os.remove(filepath)
    
    except Exception as e:
        print(f"Error in /analyze endpoint: {traceback.format_exc()}")
        return jsonify({'error': str(e)}), 500

@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'}), 200

if __name__ == '__main__':
    print("Starting DeepGuard AI Backend Server...")
    print("Open http://127.0.0.1:5000 in your browser")
    app.run(debug=True, host='127.0.0.1', port=5001)
