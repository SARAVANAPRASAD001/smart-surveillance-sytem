import cv2

face_cascade = cv2.CascadeClassifier(
    cv2.data.haarcascades +
    "haarcascade_frontalface_default.xml"
)

camera = cv2.VideoCapture(0)

ret, frame1 = camera.read()
ret, frame2 = camera.read()

while True:

    frame = frame1.copy()

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_cascade.detectMultiScale(
        gray,
        scaleFactor=1.1,
        minNeighbors=5
    )

    for (x, y, w, h) in faces:

        cv2.rectangle(
            frame,
            (x, y),
            (x+w, y+h),
            (0,255,0),
            2
        )

        cv2.putText(
            frame,
            "Face Detected",
            (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0,255,0),
            2
        )

    diff = cv2.absdiff(frame1, frame2)

    gray_diff = cv2.cvtColor(
        diff,
        cv2.COLOR_BGR2GRAY
    )

    blur = cv2.GaussianBlur(
        gray_diff,
        (5,5),
        0
    )

    _, thresh = cv2.threshold(
        blur,
        20,
        255,
        cv2.THRESH_BINARY
    )

    contours, _ = cv2.findContours(
        thresh,
        cv2.RETR_TREE,
        cv2.CHAIN_APPROX_SIMPLE
    )

    motion_found = False

    for contour in contours:

        if cv2.contourArea(contour) < 1000:
            continue

        motion_found = True

    if motion_found:

        cv2.putText(
            frame,
            "Motion Detected",
            (20,50),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0,0,255),
            2
        )

    cv2.imshow(
        "Smart Camera Monitoring System",
        frame
    )

    key = cv2.waitKey(1)

    if key == ord('s'):

        cv2.imwrite(
            "captured_image.jpg",
            frame
        )

        print("Image Saved")

    if key == 27:
        break

    frame1 = frame2
    ret, frame2 = camera.read()

camera.release()
cv2.destroyAllWindows()