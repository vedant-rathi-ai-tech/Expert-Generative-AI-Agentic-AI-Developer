import numpy as np
import cv2

# Load the haar cascade for face detection
face_classifier = cv2.CascadeClassifier(r'C:\Users\vedur\Gen AI & Agentic AI\OpenCV\haar_cascade_classifier_basic_project\haar_cascade_xml_files\haarcascade_frontalface_default.xml')

# Load the image
image = cv2.imread(r'D:\Gen AI & Agentic AI - Part 2\24th - Open CV\Face.jpg')

# check if the image is loaded correctly
if image is None :
    print('Error : Image not found, or cannot be loaded')
    exit()

# Convert the image to grayscale
gray = cv2.cvtColor(image,cv2.COLOR_BGR2GRAY)
    
# Run the haar cascade face detector on grayscale images &
# return coordinates of detected faces as a list of rectangles
faces = face_classifier.detectMultiScale(gray,1.3,5)


# Check if any faces are detected
if faces is None:
    print('No faces detected')
else :
    # Draw rectangle around the face
    for (x,y,w,h) in faces:   # (x,y) is top left corner (w,h) is width and height of face
              cv2.rectangle(image,(x,y),(x+w,y+h),(255,0,0),2)

# Display the output image
cv2.imshow('Face Detection', image)
cv2.waitKey(0)  # Wait for a key press to close the window
# Close all OpenCV windows
cv2.destroyAllWindows()

