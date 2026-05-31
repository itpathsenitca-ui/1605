import cv2
from utils.createSetting import range
from utils.resizeFrame import resizeFrame
from utils.findPontsRed import find_points
from utils.drawContours import drawContours
from utils.get_points_top import get_top_points
from utils.get_h import calculate_box_height
while True:
    img1 = cv2.imread("./img/photo_5447115728428405764_y.jpg")
    img2 = cv2.imread("./img/photo_5447115728428405765_y.jpg")
    img1 = resizeFrame(img1, 0.5)
    img2 = resizeFrame(img2, 0.5)
    result = find_points(img1)
    result1 = find_points(img2)

    print(result["contRED"])
    print(result["contBlue"])
    drawContours(img1, result["contRED"])
    drawContours(img1, result["contBlue"])
    drawContours(img2, result1["contRED"])
    drawContours(img2, result1["contBlue"])

    xRed1, yRed1 = get_top_points((result1["contRED"]))
    xBlue1, yBlue1 = get_top_points((result1["contBlue"]))
    xRed2, yRed2 = get_top_points((result["contRED"]))
    xBlue2, yBlue2 = get_top_points((result["contBlue"]))

    cv2.circle(img2, (xRed1, yRed1), 5, (255, 0, 0), -1)
    cv2.circle(img2, (xBlue1, yBlue1), 5, (255, 0, 0), -1)
    cv2.circle(img1, (xRed2, yRed2), 5, (255, 0, 0), -1)
    cv2.circle(img1, (xBlue2, yBlue2), 5, (255, 0, 0), -1)





    cv2.imshow("Frame2", img2)
    cv2.imshow("Frame1", img1)
    hsv1 = cv2.cvtColor(img1, cv2.COLOR_BGR2HSV)
    hsv2 = cv2.cvtColor(img2, cv2.COLOR_BGR2HSV)
    lower, upper = range()
    mask1 = cv2.inRange(hsv1, lower, upper)
    mask2 = cv2.inRange(hsv2, lower, upper)
    cv2.imshow("mask1", mask1)
    cv2.imshow("mask2", mask2)

    h = calculate_box_height(xRed1, xRed2, xBlue1, xBlue2)
    print(h)

    cv2.waitKey(1)

