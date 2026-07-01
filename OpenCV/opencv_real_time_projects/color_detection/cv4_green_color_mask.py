import cv2
import numpy as np

# Create a VideoCapture Object to capture video from the webcam
capture_video = cv2.VideoCapture(0)

while True:
    
    # Read a frame from webcam
    _,frame = capture_video.read()
    
    # Convert the color space from BGR to HSV
    hsv_frame = cv2.cvtColor(frame,cv2.COLOR_BGR2HSV)
    
    # Define the lower and upper bounds for green color in HSV
    lower_green = np.array([40, 100, 100])
    upper_green = np.array([102, 255, 255])
    
    # Create a green mask using the lower and upper bounds
    green_mask = cv2.inRange(hsv_frame,lower_green,upper_green)
    
    # Apply the green mask to the original frame to get the green color in the video
    green_result = cv2.bitwise_and(frame,frame,mask = green_mask)
    
    # Display original frame, green mask and green result
    cv2.imshow('Orginal Video',frame)
    cv2.imshow('Green Mask',green_mask)
    cv2.imshow('Green Color Detection',green_result)
    
    key = cv2.waitKey(1)
    if key == 13:
        break

# Release the video capture object and close all opencv windows
capture_video.release()
cv2.destroyAllWindows()