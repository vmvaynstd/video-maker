# app/server.py

from flask import Flask, request, jsonify
import os
from werkzeug.utils import secure_filename
from .utils import process_zip_to_video

UPLOAD_FOLDER = '/app/uploads'
VIDEO_OUTPUT_FOLDER = '/app/videos'

os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(VIDEO_OUTPUT_FOLDER, exist_ok=True)

app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = UPLOAD_FOLDER

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return jsonify({'error': 'No file part in the request'}), 400

    file = request.files['file']
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    filename = secure_filename(file.filename)
    zip_path = os.path.join(app.config['UPLOAD_FOLDER'], filename)
    file.save(zip_path)

    output_path = os.path.join(VIDEO_OUTPUT_FOLDER, filename.replace('.zip', ''))

    try:
        process_zip_to_video(zip_path, output_path)
        return jsonify({'message': 'Video created', 'video_path': f'/videos/{os.path.basename(output_path)}'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500
    
if __name__ == '__main__':
    # When running inside Docker, listen on all available interfaces (0.0.0.0)
    # The port should match the EXPOSE and port mapping in docker-compose.yml (5000)
    app.run(host='0.0.0.0', port=5000)
