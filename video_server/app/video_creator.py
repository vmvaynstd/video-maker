# app/video_creator.py

import os
import cv2

def create_video_from_pngs(image_folder, output_video_path, fps=30):
    images = []
    for img_name in sorted(os.listdir(image_folder)):
        if img_name.lower().endswith('.jpg'):
            img_path = os.path.join(image_folder, img_name)
            images.append(img_path)

    if not images:
        raise RuntimeError(f"No JPG images found in {image_folder}")

    first_image = cv2.imread(images[0])
    height, width, _ = first_image.shape
    frame_size = (width, height)

    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_video_path, fourcc, fps, frame_size)

    for image_path in images:
        img = cv2.imread(image_path)
        if img.shape[:2] != (height, width):
            img = cv2.resize(img, frame_size)
        out.write(img)
    out.release()
