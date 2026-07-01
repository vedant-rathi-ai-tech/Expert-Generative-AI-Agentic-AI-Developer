import cv2
import numpy as np
import time

# Create the haar cascade classifier for pedestrian detection
body_detector = cv2.CascadeClassifier(r'C:\Users\vedur\Gen AI & Agentic AI\OpenCV\haar_cascade_classifier_basic_project\haar_cascade_xml_files\haarcascade_fullbody.xml')

# Check if the cascade file was loaded properly
if body_detector.empty():
    print("Error loading cascade file")
    exit()  

# Load the video file
cap = cv2.VideoCapture(r'D:\Gen AI & Agentic AI - Part 2\24th - Open CV\walking.avi')

# Check if the video file was opened properly
if not cap.isOpened():
    print("Error opening video file")
    exit()
    
print("Video file opened successfully")

while cap.isOpened():
    ret,frame = cap.read()
    
    if ret == False:
        print("End of video file reached")
        break
    # Convert the frame to grayscale
    gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    
    # Fetch the boundary of the detected pedestrians
    bodies = body_detector.detectMultiScale(gray,scaleFactor=1.2,minNeighbors= 3,minSize= (50,50),flags = cv2.CASCADE_SCALE_IMAGE)
    
    # Draw rectangles around the detected pedestrains in the original frame
    for (x,y,w,h) in bodies:
        cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
        
    # Display the output frame
    cv2.imshow('Pedestrain Detection',frame)
    
    # Press Enter(code : 13) to exit the video before it ends
    if cv2.waitKey(1) == 13:
        print("Video playback interrupted by user")
        break
    time.sleep(0.05) # Add a small delay to control the playback speed
    
# Release the video capture object and close all opencv windows
cap.release()
cv2.destroyAllWindows()
        
