
import cv2
import mediapipe as mp

filters=["normal","gray","blur","negative"]
index=0

cap=cv2.VideoCapture(0)

while True:
    ok,frame=cap.read()
    if not ok:
        break

    f=filters[index]

    if f=="gray":
        frame=cv2.cvtColor(frame,cv2.COLOR_BGR2GRAY)
    elif f=="blur":
        frame=cv2.GaussianBlur(frame,(15,15),0)
    elif f=="negative":
        frame=cv2.bitwise_not(frame)

    cv2.imshow("Gesture Photo App (press F=change, C=capture, Q=quit)",frame)

    key=cv2.waitKey(1)

    if key==ord("f"):
        index=(index+1)%len(filters)

    elif key==ord("c"):
        cv2.imwrite("captured_photo.jpg",frame)

    elif key==ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
