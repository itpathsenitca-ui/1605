import cv2


def drawContours(img, cont):
    x,y,w,h = cv2.boundingRect(cont)
    cv2.rectangle(img, (x,y), (x+w, y+h),(255, 0,0), 2 )