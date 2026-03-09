import pyautogui
import time
import bitarray
start = (1074, 844)
diff = 48
def read_frame():
    bits = []
    for i in range(12):

        if pyautogui.pixelMatchesColor(start[0] + i * diff, start[1], (255, 255, 255), tolerance=20):
            bits.append(0)
        else:
            bits.append(1)
    time.sleep(0.5)
    print("Read bits:", bits)
    byte_value = bitarray.bitarray(bits)
    byte_value.reverse()
    return int(byte_value.to01(),2)

if __name__ == "__main__":
    time.sleep(1)
    print(read_frame()-1)
