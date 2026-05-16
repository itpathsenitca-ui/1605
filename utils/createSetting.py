import cv2
cv2.namedWindow("g")
def noth(x):
    pass
cv2.createTrackbar("Hmin","g", 0, 255,noth)
cv2.createTrackbar("Smin","g", 0, 255,noth)
cv2.createTrackbar("Vmin","g", 0, 255,noth)
cv2.createTrackbar("Hmax","g", 0, 255,noth)
cv2.createTrackbar("Smax","g", 0, 255,noth)
cv2.createTrackbar("Vmax","g", 0, 255,noth)
def range():
    return (cv2.getTrackbarPos("Hmin","g"),
            cv2.getTrackbarPos("Smin","g"),
            cv2.getTrackbarPos("Vmin","g")),(cv2.getTrackbarPos("Hmax","Setting"),
            cv2.getTrackbarPos("Smax","g"),
            cv2.getTrackbarPos("Vmax","g"))