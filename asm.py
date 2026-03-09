from pathlib import Path
import cv2
import re
from pprint import pprint as fancyprint
import time
root = Path("./backups/badapple")
frames = [p for p in root.rglob("*.png") if p.is_file()]


def sort_key(p):
    folder_number = int(p.parent.name)
    frame_number = int(re.search(r'frame_(\d+)\.png', p.name).group(1))
    return (folder_number, frame_number)

frames.sort(key=sort_key)
fps = 15
num_frames = len(frames)
output_file = "badapple.mp4"
frame_img = cv2.imread(frames[0], cv2.IMREAD_UNCHANGED)
height, width, _ = frame_img.shape
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter(output_file, fourcc, fps, (width, height))
start_time = time.time()
for index, frame in enumerate(frames):
    frame_img = cv2.imread(frame, cv2.IMREAD_UNCHANGED)
    out.write(frame_img)

    elapsed = time.time() - start_time
    current_fps = index / elapsed
    print(f"done {frame}, FPS: {current_fps:.2f}, {(index/len(frames))*100:.2f}%")

out.release()