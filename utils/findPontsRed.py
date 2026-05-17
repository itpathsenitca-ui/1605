import numpy as np, cv2

lowerPointBlue = np.array([45,59, 128])
upperPointBlue = np.array([120,255, 215])

lowerPointRED = np.array([0,0, 255])
upperPointRED = np.array([255,255, 255])

def find_points(img):
    hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
    maskBlue = cv2.inRange(hsv, lowerPointBlue, upperPointBlue)
    maskRed = cv2.inRange(hsv, lowerPointRED, upperPointRED)
    contoursBlue,_ = cv2.findContours(maskBlue, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    contoursRed,_ = cv2.findContours(maskRed, cv2.RETR_LIST, cv2.CHAIN_APPROX_SIMPLE)
    contBlue = max(contoursBlue, key=cv2.contourArea)
    contRed = max(contoursRed, key=cv2.contourArea)

    cv2.imshow("frameBlue", maskBlue)
    cv2.imshow("frameRED", maskRed)
    return ({"contRED":contRed, "contBlue":contBlue})

