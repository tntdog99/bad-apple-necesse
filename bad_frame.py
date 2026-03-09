from verify import verify_frame
from rich.prompt import Prompt
import pyautogui
import time
from pathlib import Path
import os
import msvcrt
import threading
import json
from flask import Flask, request

import sys
import msvcrt





twilio_support = False
twilio_client = None
twilio_number = None
user_number = None
sms_queue = None
client = None
def init():
    global twilio_support, twilio_client, twilio_number, user_number, sms_queue
    if twilio_support == True:
        from queue import Queue, Empty
        from twilio.twiml.messaging_response import MessagingResponse
        from pyngrok import ngrok

        sms_queue = Queue()
        client = twilio_client
lever_pos = (961, 542)
diff = 3
start_pos = ((-159, 81),(-156, 126))

def bypass_and_correct(cords):
    for cord in cords:
        print(cord)
        time.sleep(1)
        pyautogui.write(f"\n/setposition surface {start_pos[0][0]} {start_pos[0][1] + cord[1] * diff}\n")
        pyautogui.moveTo(lever_pos[0], lever_pos[1], duration=0.15)
        time.sleep(0.2)
        pyautogui.click(button='right', duration=0.2)
        time.sleep(0.2)
        pyautogui.write(f"\n/setposition surface {start_pos[1][0] + cord[0] * diff} {start_pos[1][1]}\n")
        pyautogui.moveTo(lever_pos[0], lever_pos[1], duration=0.15)
        time.sleep(0.2)
        pyautogui.click(button='right', duration=0.2)
        time.sleep(0.2)
        pyautogui.write(f"\n/setposition surface {start_pos[0][0]} {start_pos[0][1] + cord[1] * diff}\n")
        pyautogui.moveTo(lever_pos[0], lever_pos[1], duration=0.15)
        time.sleep(0.2)
        pyautogui.click(button='right', duration=0.2)
        time.sleep(0.2)
        pyautogui.write(f"\n/setposition surface {start_pos[1][0] + cord[0] * diff} {start_pos[1][1]}\n")
        pyautogui.moveTo(lever_pos[0], lever_pos[1], duration=0.15)
        time.sleep(0.2)
        pyautogui.click(button='right', duration=0.2)
        time.sleep(1)
        pyautogui.write("\n/setposition surface -131 250\n")





def read_console_nonblocking():
    if msvcrt.kbhit():
        line = []
        while True:
            ch = msvcrt.getwch()
            if ch in ('\r', '\n'):
                print()
                break
            elif ch == '\x08':  # backspace
                if line:
                    line.pop()
                    print('\b \b', end='', flush=True)
            else:
                line.append(ch)
                print(ch, end='', flush=True)
        return ''.join(line).strip().lower()
    return None
def correct_frame(frames, frame_counter):
    time.sleep(1)


    frame_idx = frame_counter
    pyautogui.write("\n/rain clear\n")
    pyautogui.write("\n/clearall\n")
    time.sleep(0.1)
    is_equal, diff_coords = verify_frame(frame_idx, frames)
    if is_equal:
        return False

    print("FRAME WRONG, STOPPING TILL INPUT")
    # send SMS notify
    if twilio_support == True:
        message = client.messages.create( # type: ignore
            from_=twilio_number,
            body=f'frame {frame_idx} incorrect!',
            to=user_number
        )

    print(f"frame {frame_idx} wrong")
    print("type yes/no and press enter")

    answer = None

    while answer is None:

        breakpoint()
        time.sleep(0.05)

    time.sleep(10)
    if answer == "yes":
        print("BYPASSING STORAGE, WRITING DIRECTLY TO SCREEN")
        bypass_and_correct(diff_coords)
        return True
    else:

        print('waiting till input')
        input()
        time.sleep(1)
        return True
