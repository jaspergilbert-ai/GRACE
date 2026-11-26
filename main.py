from picamera2 import Picamera2
import cv2
import csv
import numpy as np
import time
width = 256
height = 144
picam2 = PiCamera2()
config = picam2.create_preview_configuration(main={"size": (640, 480), "format": "RGB888"})
picam2.configure(config)
picam2.start()
while True:
    frame=picam2.capture_array()
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    np_array = cv2.resize(frame, (width, height))
    frame = cv2.resize(frame, (width, height))
    cv2.imshow('Cool Skibidi Sigma App Name', frame)
    with open("videoFeed.csv", "w", newline="") as f:
        writer = csv.writer(f)
        for row in np_array:
            writer.writerow(row)
    key = cv2.waitKey(1) & 0xFF
    if key == ord("q"):
        break
    time.sleep(0.5)
picam2.stop()
cv2.destroyAllWindows()
