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
        fileCount+=1
        rval, frame = vc[x].read()
        if not rval:
            finished[x] = True
            continue
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        frame = cv2.resize(frame, (width, height))
        with open(f"videoFeed{fileCount}.csv", "w", newline="") as f:
            writer = csv.writer(f)
            for row in frame:
                writer.writerow(row)
    if all(finished):
        break
