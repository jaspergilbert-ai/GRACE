import cv2
import csv

vc = cv2.VideoCapture("Video.mp4")

# Print the video's true properties first
total_frames = int(vc.get(cv2.CAP_PROP_FRAME_COUNT))
fps = vc.get(cv2.CAP_PROP_FPS)
print(f"Video says: {total_frames} total frames at {fps} FPS")

vcCount = 0
width = 256
height = 128

while True:
    rval, frame = vc.read()
    
    # MUST be right here before cvtColor, otherwise it crashes on the last frame
    if not rval:
        break
        
    vcCount += 1
    frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    np_array = cv2.resize(frame, (width, height))  # Keeping resize makes it 10x faster
    
    with open(f"videoFeed{vcCount}.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerows(np_array)

vc.release()
print(f"Finished! Actually extracted {vcCount} files.")
