import cv2

camera = cv2.VideoCapture(0)

while True:
    success, frame = camera.read()

    blur = cv2.GaussianBlur(frame, (15,15), 0)

    cv2.imshow("Original", frame)
    cv2.imshow("Blur", blur)

    if cv2.waitKey(1) == 27:
        break

camera.release()
cv2.destroyAllWindows()