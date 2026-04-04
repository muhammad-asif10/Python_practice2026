import cv2
from cap_from_youtube import cap_from_youtube
from ultralytics import YOLO

#
video_url = "https://youtu.be/Snyg0RqpVxY"
# video_url = "https://youtu.be/Y1jTEyb3wiI?si=WVVxLIOg58cMtWmm"
# video_url = "https://youtu.be/KBsqQez-O4w?si=uLLtYY6xVBnXXS_0"
# video_url = "https://youtu.be/CftLBPI1Ga4?si=KmBANGTq1paEeyB0"
# video_url = "https://youtu.be/lfYYtQ1Ah04?si=Lbl3q5G5SCqmC9uJ"
cap = cap_from_youtube(video_url, resolution="720p")

start_time = 5
cap.set(cv2.CAP_PROP_POS_FRAMES, start_time * cap.get(cv2.CAP_PROP_FPS))

# Load YOLOv8 model
model = YOLO("yolov8m.pt")

cv2.namedWindow("YOLOv8 Detection", cv2.WINDOW_NORMAL)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)

    for r in results:
        boxes = r.boxes

        for box in boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            confidence = float(box.conf[0])
            class_id = int(box.cls[0])

            label = f"{model.names[class_id]}: {confidence:.2f}"

            cv2.rectangle(frame, (x1, y1), (x2, y2), (0,255,0), 2)
            cv2.putText(frame, label, (x1, y1-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0,255,0), 2)

    cv2.imshow("YOLOv8 Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()