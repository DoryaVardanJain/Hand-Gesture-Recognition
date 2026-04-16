import cv2
import numpy as np
import math

# Mac camera backend
cap = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

print("Press ESC to exit")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    # Resize for performance (Mac fix)
    frame = cv2.resize(frame, (640, 480))
    frame = cv2.flip(frame, 1)

    # ROI (hand box)
    roi = frame[100:400, 100:400]
    cv2.rectangle(frame, (100, 100), (400, 400), (0, 255, 0), 2)

    # Convert to HSV
    hsv = cv2.cvtColor(roi, cv2.COLOR_BGR2HSV)

    # Skin color range (Mac optimized)
    lower_skin = np.array([0, 30, 60])
    upper_skin = np.array([20, 150, 255])

    # Mask
    mask = cv2.inRange(hsv, lower_skin, upper_skin)

    # Noise removal (improved)
    kernel = np.ones((3, 3), np.uint8)
    mask = cv2.GaussianBlur(mask, (7, 7), 0)
    mask = cv2.medianBlur(mask, 5)
    mask = cv2.dilate(mask, kernel, iterations=3)
    mask = cv2.erode(mask, kernel, iterations=2)

    # Find contours
    contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    gesture = "No Hand"

    if len(contours) > 0:
        cnt = max(contours, key=lambda x: cv2.contourArea(x))
        area = cv2.contourArea(cnt)

        if area > 3000:
            hull = cv2.convexHull(cnt)
            hull_area = cv2.contourArea(hull)

            # Avoid division error
            if hull_area == 0:
                continue

            solidity = float(area) / hull_area

            cv2.drawContours(roi, [cnt], -1, (0, 255, 0), 2)
            cv2.drawContours(roi, [hull], -1, (0, 0, 255), 2)

            hull_indices = cv2.convexHull(cnt, returnPoints=False)

            count_defects = 0

            if hull_indices is not None and len(hull_indices) > 3:
                defects = cv2.convexityDefects(cnt, hull_indices)

                if defects is not None:
                    for i in range(defects.shape[0]):
                        s, e, f, d = defects[i][0]

                        start = tuple(cnt[s][0])
                        end = tuple(cnt[e][0])
                        far = tuple(cnt[f][0])

                        a = math.dist(start, end)
                        b = math.dist(start, far)
                        c = math.dist(end, far)

                        # Avoid math error
                        if b * c == 0:
                            continue

                        angle = math.acos((b*b + c*c - a*a) / (2*b*c)) * 57

                        if angle <= 90:
                            count_defects += 1
                            cv2.circle(roi, far, 5, (255, 0, 0), -1)

                        cv2.line(roi, start, end, (0, 255, 0), 2)

            fingers = count_defects + 1

            # 🎯 Gesture Classification
            if solidity > 0.9:
                gesture = "FIST ✊"

            elif fingers == 1:
                gesture = "1 Finger ☝️"

            elif fingers == 2:
                gesture = "PEACE ✌️"

            elif fingers == 3:
                gesture = "3 Fingers"

            elif fingers == 4:
                gesture = "4 Fingers"

            elif fingers >= 5:
                gesture = "OPEN HAND ✋"

    # Display result
    cv2.putText(frame, gesture, (30, 60),
                cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 0, 255), 3)

    cv2.imshow("Hand Gesture", frame)
    cv2.imshow("Mask", mask)

    # Exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()