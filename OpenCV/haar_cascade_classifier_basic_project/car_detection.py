import cv2
import numpy as np

# Load the haar cascade file for car detection
car_classifier = cv2.CascadeClassifier(r'C:\Users\vedur\Gen AI & Agentic AI\OpenCV\haar_cascade_classifier_basic_project\haar_cascade_xml_files\haarcascade_car.xml')

# Check if the haar cascade file is loaded properly
if car_classifier.empty():
    print("Error loading car cascade")
    exit()
    
# Video Path
video_path = r'D:\Gen AI & Agentic AI - Part 2\24th - Open CV\cars.avi'

# Load the video
cap = cv2.VideoCapture(video_path)

# Check if the video is loaded correctly
if not cap.isOpened():
    print("Error opening video file")
    exit()
    
print("Video loaded successfully.Starting car detection...")

while cap.isOpened():
     # Read a frame from the video
     ret,frame = cap.read()
     
     if not ret:
         print('End of video stream or error reading the video')
         break
     
     # Convert the frame to grayscale for better detection
     gray = cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
     
     # Display the original frame
     cv2.imshow('Original Video',frame)
     
     # Detect cars in the frame
     cars = car_classifier.detectMultiScale(gray,scaleFactor=1.1, minNeighbors = 3,minSize=(30,30),flags = cv2.CASCADE_SCALE_IMAGE)
     
     # Draw rectangles around the detected cars
     for (x,y,w,h) in cars:
         cv2.rectangle(frame,(x,y),(x+w,y+h),(0,0,255),2)
         
     # Display the frame with detected cars
     cv2.imshow('Car Detection',frame)
     
     # Exit the loop when Enter key is pressed
     if cv2.waitKey(1) == 13: #13 is Enter key 
         print("Exiting car detection...")
         break
     
     # Optinal : Add a small delay between frames(to make the processing smoother)
     #time.sleep(0.05)
     
     
# Release the video capture object and close all OpenCV windows
cap.release()
cv2.destroyAllWindows()
      
