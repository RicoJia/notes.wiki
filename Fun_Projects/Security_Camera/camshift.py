import numpy as np
import cv2
cv2.namedWindow("preview")
cap = cv2.VideoCapture(2)

# take first frame of the video
ret, frame = cap.read()
# setup initial location of window
x, y, width, height = 100, 100, 200, 200

track_window = (x, y ,width, height)


SET_ROI = False
def mouse_drawing(event, x_temp, y_temp, flags, params):
    if event == cv2.EVENT_LBUTTONDOWN:
        lip_height = 100
        lip_width= 100
        global SET_ROI, x,y
        x = x_temp
        y = y_temp
        SET_ROI = True

cv2.setMouseCallback("preview", mouse_drawing)

while (SET_ROI==False): 
    cv2.imshow("preview", frame)
    rval, frame = cap.read()
    key = cv2.waitKey(20)
    if key == 27: # exit on ESC
        break

FIRST_PASS=True
while(1):
    
    ret, frame = cap.read()
    if ret == True:
        if FIRST_PASS: 
            FIRST_PASS = False
            roi = frame[y:y+height, x : x+width]
            print("x: ", x, "y: ", y)
            # hsv_roi = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)
            # mask = cv2.inRange(hsv_roi, np.array((0., 60., 32.)), np.array((180., 255., 255)))
            # roi_hist = cv2.calcHist([hsv_roi], [0], mask, [180], [0, 180])
            # cv2.normalize(roi_hist, roi_hist, 0, 255,cv2.NORM_MINMAX)
            # # Setup the termination criteria, either 10 iteration or move by atleast 1 pt
            # term_crit = ( cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 10, 1)
            cv2.imshow('roi',roi)

        
        #
        #     hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
        #     dst = cv2.calcBackProject([hsv], [0], roi_hist, [0, 180], 1)
        #     # apply meanshift to get the new location
        #     ret, track_window = cv2.CamShift(dst, track_window, term_crit)
        #
        #     # Draw it on image
        #     pts = cv2.boxPoints(ret)
        #     print(pts)
        #     pts = np.int0(pts)
        #     final_image = cv2.polylines(frame, [pts], True, (0, 255, 0), 2)
        #     #x,y,w,h = track_window
        #     #final_image = cv2.rectangle(frame, (x,y), (x+w, y+h), 255, 3)
        #
        #     cv2.imshow('dst', dst)
        #     cv2.imshow('final_image',final_image)
        #     k = cv2.waitKey(30) & 0xff
        #     if k == 27:
        #         break
        # else:
        #     break
