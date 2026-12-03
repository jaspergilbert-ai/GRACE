import subprocess
import cv2
import csv
import numpy as np
import time
def get_length(filename):
    result = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                             "format=duration", "-of",
                             "default=noprint_wrappers=1:nokey=1", filename],
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT)
    return float(result.stdout)
VideoStartTime = time.time()
vcCount = 0
width = 256
height = 128
VideoRunTime = time.time()-VideoStartTime
vc = cv2.VideoCapture("Video.mp4")
while True:
    vcCount+=1
    rval, frame = vc.read()
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    np_array = frame
    with open(f"videoFeed{vcCount}.csv", "w", newline="") as f:
        writer = csv.writer(f)
        for row in np_array:
            writer.writerow(row)
    VideoRunTime = time.time()-VideoStartTime
    if not rval:
        break
