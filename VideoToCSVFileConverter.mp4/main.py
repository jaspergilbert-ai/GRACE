"""
USAGE INSTRUCTIONS:

1. Open the file in vscode so that this code isn't within a folder.
2. In the same folder, put in your videos.
3. Rename them to follow this naming scheme:
   a. Starts with Video1.mp4
   b. Increments the number attached to each video.
   c. Repeat step b until all videos have been complete.
4. Run the program
"""

import cv2
import csv
fileCount = 0
numOfVideos = int(input("How many videos are there?"))
vc = []
for x in range(numOfVideos):
    vc.append(cv2.VideoCapture(f"Video{x+1}.mp4"))
width = 256
finished = [False] * numOfVideos
height = 128
while True:  
    for x in range(len(vc)):
        if finished[x]:
            continue
        rval, frame = vc[x].read()
        if not rval:
            finished[x] = True
            continue
        fileCount+=1
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        frame = cv2.resize(frame, (width, height))
        with open(f"videoFeed{fileCount}.csv", "w", newline="") as f:
            writer = csv.writer(f)
            for row in frame:
                writer.writerow(row)
    if all(finished):
        break
