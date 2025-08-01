# app/utils.py

import zipfile
import os
import tempfile
import shutil
from .video_creator import create_video_from_pngs

def extract_zip_to_temp(zip_path):
    temp_dir = tempfile.mkdtemp()
    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        zip_ref.extractall(temp_dir)
    return temp_dir

def process_zip_to_video(zip_path, output_video_path, fps=30):
    extracted_dir = extract_zip_to_temp(zip_path)
    print(extracted_dir)
    screen_dir = extracted_dir+"/screen"    
    webcam_dir = extracted_dir+"/webcam"    
    screen_video = output_video_path+"_screen.mp4"
    webcam_video = output_video_path+"_webcam.mp4"
    try:
        create_video_from_pngs(screen_dir, screen_video, fps)
        create_video_from_pngs(webcam_dir, webcam_video, fps)
    finally:
        shutil.rmtree(extracted_dir)
