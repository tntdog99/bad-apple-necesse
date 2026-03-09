import cv2
import time
import numpy as np
start_pos = (20, 30)
diff = 96
def verify_frame(frame_idx, frames):
    try:
        frame = frames[frame_idx]   
    except IndexError:
        frame = frames[0]
    print(f"Verifying frame {frame_idx}...")
    image = cv2.imread(f"./frames/frame_{frame_idx}.png")

    image_array = []
    coords = []

    for y in range(15):
        for x in range(27):
            px = start_pos[0] + x * diff
            py = start_pos[1] + y * diff

            if (image[py, px][0] >= 150 and
                image[py, px][1] >= 150 and
                image[py, px][2] >= 150):
                image_array.append(1)
            else:
                image_array.append(0)

            coords.append((x, y))

    image_array = np.array(image_array)



    frame_flat = frame.flatten()

    diff_coords = []
    for i in range(len(image_array)):
        if image_array[i] != frame_flat[i]:
            diff_coords.append(coords[i])

    is_equal = len(diff_coords) == 0

    if frame.size == image_array.size:
        print(frame.reshape(15,27),"\n--------\n",image_array.reshape(15,27))
    else:
        print(frame,"\n--------\n",image_array.reshape(15,27))
    print("Differences at coordinates:")
    print(diff_coords)
    return is_equal, diff_coords


if __name__ == "__main__":
    from decoder import decode
    frames = decode("badgame.avi", use_delta=False)
    print(frames[21])
    verify_frame(19, frames)