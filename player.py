import time
import pyautogui
from pathlib import Path
import os
import bad_frame
import shutil
from binary import read_frame
screenshot_path = Path("C:/Users/epicg/AppData/Roaming/Necesse/screenshots/")
display_pos = [-117, 150]
base_control_pos = [-131, 250]
levers = [(938, 490),(960, 490),(986, 491),(1007, 487),(935, 579),(960, 577),(984, 580),(1008, 579)]#posisons of the levers on screen
terminal_size = shutil.get_terminal_size(fallback=(80, 24))
row_col_dict = {'row0': [0,levers[4]],# load all lever positons and room number, yes its all hard coded and it is bad, when did i ever say this code was good?
                'row1': [0,levers[5]],
                'row2': [0,levers[7]],
                'row3': [0,levers[6]],
                'row4': [0, levers[0]],
                'row5': [0, levers[1]],
                'row6': [0, levers[3]],
                'row7': [0,levers[2]],
                'row8': [1,levers[4]],
                'row9': [1,levers[5]],
                'row10': [1,levers[7]],
                'row11': [1,levers[6]],
                'row12': [1, levers[0]],
                'row13': [1, levers[1]],
                'row14': [1, levers[3]],
                'clock': [1,levers[2]],
                'col0': [2,levers[4]],
                'col1': [2,levers[5]],
                'col2': [2,levers[7]],
                'col3': [2,levers[6]],
                'col4': [2, levers[0]],
                'col5': [2, levers[1]],
                'col6': [2, levers[3]],
                'col7': [2,levers[2]],
                'col8': [3,levers[4]],
                'col9': [3,levers[5]],
                'col10': [3,levers[7]],
                'col11': [3,levers[6]],
                'col12': [3, levers[0]],
                'col13': [3, levers[1]],
                'col14': [3, levers[3]],
                'col15': [3,levers[2]],
                'col16': [4,levers[4]],
                'col17': [4,levers[5]],
                'col18': [4,levers[7]],
                'col19': [4,levers[6]],
                'col20': [4, levers[0]],
                'col21': [4, levers[1]],
                'col22': [4, levers[3]],
                'col23': [4,levers[2]],
                'col24': [5, levers[0]],
                'col25': [5, levers[1]],
                'col26': [5, levers[3]],
                'frame': [5,levers[2]],
                }

def tp_to_pos(pos, offset=0):
    pyautogui.write(f"\n/setposition surface {pos[0] + (int(offset) * 7)} {pos[1]}\n")


current_room = 0

def flick(name, ops_total, idx, frames):
    global current_room
    lever = row_col_dict.get(name)

    lever_room, lever_pos = lever[0], lever[1]
    if ops_total and ops_total > 0:
        frame_count = f"{idx+1}/{ops_total}"
    else:
        frame_count = "?/?"
    print(f"Flicking '{name}' (room {lever_room}) [{frame_count}] at {lever_pos}")

    if current_room != lever_room:#if not in the correct room teleport to the correct room
        tp_to_pos(base_control_pos, lever_room)
        current_room = lever_room
        time.sleep(0.2)

    pyautogui.moveTo(lever_pos[0], lever_pos[1], duration=0.15)
    time.sleep(0.15)
    pyautogui.click(button='right', duration=0.2)

    if name == 'clock':#load entire array when flicking clock, if this is not here the entire thing breaks
        tp_to_pos([-131, 120])
        time.sleep(0.2)
        tp_to_pos((-50, 150))
        time.sleep(0.2)
        tp_to_pos(base_control_pos, current_room)
        #check if display frame lights are on
        #if two out of the three are on go to display and take a screenshot
        time.sleep(2)
        pixel_states = []
        poses = [(963, 675),(980, 677), (1007, 673)]
        pyautogui.write("\n/rain clear\n")
        pyautogui.write("\n/time day\n")
        pyautogui.write("\n/clearall\n")
        frame_counter = (read_frame() -1)
        for i in poses:
            pixel = pyautogui.pixel(i[0], i[1])
            
            print(f"Pixel at {i}: {pixel}")
            if pixel >= (244, 244, 244):
                pixel_states.append(True)
            else:
                pixel_states.append(False)
        print(f"Display pixel states: {pixel_states}")
        if pixel_states.count(True) >= 2:

            print("Taking screenshot of display")

            
            time.sleep(1)

            pyautogui.write("\n/rain clear\n")
            pyautogui.write("\n/time day\n")
            pyautogui.write("\n/clearall\n")
            pyautogui.press("m")#open the map and clear all wether mobs and rain
            time.sleep(0.2)
            while len(list(screenshot_path.glob("*.png"))) == 0:#wait for screenshot to appear in necessess folder
                tp_to_pos(display_pos)#move to the display to load the chunks
                time.sleep(0.2)
                pyautogui.moveTo(580, 35, duration=0.3)
                time.sleep(0.2)
                pyautogui.click(clicks=2, interval=0.2)
                time.sleep(1)
                tp_to_pos(base_control_pos, current_room)#dont move away too long to avoid the binary counter being unloaded
            pyautogui.press("m")#after screenshot appears close the map
            path = list(screenshot_path.glob("*.png"))#gets the screenshots path
            
            for i in range(10):#wait and try to move the screenshot to the frames folder and name it correctly
                if path:
                    shutil.move(str(path[0]), f"./frames/frame_{frame_counter}.png")
                    break
                else:
                    path = list(screenshot_path.glob("*.png"))
                    time.sleep(1)

            if bad_frame.correct_frame(frames, frame_counter):#if the frame is wrong take another screenshot and wait for user input inside the function
                pyautogui.write("\n/rain clear\n")
                pyautogui.write("\n/time day\n")
                pyautogui.write("\n/clearall\n")
                pyautogui.press("m")#open the map and clear all wether mobs and rain

                time.sleep(0.2)
                while len(list(screenshot_path.glob("*.png"))) == 0:#wait for screenshot to appear in necessess folder
                    tp_to_pos(display_pos)#move to the display to load the chunks
                    time.sleep(0.2)
                    pyautogui.moveTo(580, 35, duration=0.3)
                    time.sleep(0.2)
                    pyautogui.click(clicks=2, interval=0.2)
                    time.sleep(1)
                    tp_to_pos(base_control_pos, current_room)#dont move away too long to avoid the binary counter being uloaded
                    time.sleep(0.2)

                pyautogui.press("m")#after screenshot appears close the map

                path = list(screenshot_path.glob("*.png"))#gets the screenshots path
                
                for i in range(10):#wait and try to move the screenshot to the frames folder and name it correctly
                    if path:
                        shutil.move(str(path[0]), f"./frames/frame_{frame_counter}.png")
                        break
                    else:
                        path = list(screenshot_path.glob("*.png"))
                        time.sleep(1)

            
                

    time.sleep(1)

def send_ops(ops, frames):#this is a mess
    total_frames = len(ops)
    for frame_idx, op_frame in enumerate(ops):#this is a single frame
        #backup(frame_idx)
        print(terminal_size.columns * "-")
        print(f"\nProcessing frame {frame_idx+1}/{total_frames}")
        pyautogui.write("\n/rain clear\n")
        tp_to_pos(base_control_pos, current_room)
        print(op_frame)
        if not op_frame:#if frame is empty pulse clock once to seperate and then frame clock then unflick frame
            print("  Empty op_frame: toggling frame & clock sequence")
            flick('clock', 0, 0,frames)
            time.sleep(1)
            flick('frame', 0, 0,frames)
            flick('clock', 0, 0,frames)
            time.sleep(4.5)
            flick('frame', 0, 0,frames)
            continue


        for pulse_idx, pulse in enumerate(op_frame):#this is a list of things that should happen every frame and be seperated by one from every other thing
            queue = []
            cols = pulse.get("cols", [])
            rows = pulse.get("rows", [])

            for col in cols:
                name = f'col{col}'
                print(f"  Pulse {pulse_idx+1}/{len(op_frame)}: flicking {name}")
                flick(name, len(op_frame), pulse_idx, frames)
                queue.append(name)

            for row in rows:
                name = f'row{row}'
                print(f"  Pulse {pulse_idx+1}/{len(op_frame)}: flicking {name}")
                flick(name, len(op_frame), pulse_idx, frames)
                queue.append(name)
            flick('clock', 0,0, frames)
            time.sleep(4.5)

            for q_idx, op_name in enumerate(queue):#unflicks all the queued ops
                print(f"  Replaying queued op {q_idx+1}/{len(queue)}: {op_name}")
                flick(op_name, len(queue), q_idx, frames)
            if pulse_idx != len(op_frame)-1:
                flick('clock', 0,0, frames)
                time.sleep(4.5)
            print("PULSE done" + (terminal_size.columns -10) * "-")
        flick('frame',0,0, frames)
        flick('clock',0,0, frames)
        time.sleep(4.5)
        flick('frame',0,0, frames)
        print("PULSE done")
    print("all frames done clearing display", terminal_size.columns * "-")
    for i in range(30):
        flick('clock',0,0, frames)
        time.sleep(2)