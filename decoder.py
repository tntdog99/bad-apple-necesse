import cv2
import numpy as np
def decode(video_name, use_delta=True):
    cap = cv2.VideoCapture(video_name)
    video = []

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        screen = []

        for y in range(15):
            row = []
            for x in range(27):
                value = gray[y, x]
                row.append(0 if value < 128 else 1)
            screen.append(row)

        video.append(screen)

    cap.release()
    video = np.array(video)
    
    selected_video = video[::2]
    
    formatted_video = []
    last_frame = selected_video[0]
    for index, frame in enumerate(selected_video):
        if index == 0:
            if use_delta:
                formatted_frame = np.bitwise_xor(frame, np.zeros_like(frame))
            else:
                formatted_frame = frame
            formatted_video.append(formatted_frame)
            continue
        if use_delta:
            formatted_frame = np.bitwise_xor(frame, last_frame)
        else:
            formatted_frame = frame
        last_frame = frame
        formatted_video.append(formatted_frame)
    return np.array(formatted_video.copy())
if __name__ == "__main__":
    frames = decode("./badgame.avi", use_delta=False)
    print("Decoded frames shape:", frames.shape)
    print("Number of frames:", len(frames))