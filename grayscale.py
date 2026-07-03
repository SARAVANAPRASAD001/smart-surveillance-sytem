import cv2

camera = cv2.VideoCapture(0)

while True:
    success, frame = camera.read()

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    cv2.imshow("Original", frame)
    cv2.imshow("Grayscale", gray)

    if cv2.waitKey(1) == 27:
        break

camera.release()
cv2.destroyAllWindows()