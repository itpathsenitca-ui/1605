import cv2

def resizeFrame(img, size):
    return cv2.resize(img, (int(img.shape[1]*size), int(img.shape[0]*size)))