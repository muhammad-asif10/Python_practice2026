import cv2
from ultralytics import YOLO

video_path = "Drone Flight – Steelcase Munich LINC.mp4"
cap = cv2.VideoCapture(video_path)

# Optional: start from specific second
start_time = 5
fps = cap.get(cv2.CAP_PROP_FPS)
cap.set(cv2.CAP_PROP_POS_FRAMES, start_time * fps)

model = YOLO("yolov8m.pt")

cv2.namedWindow("YOLOv8 Detection", cv2.WINDOW_NORMAL)

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)

    # Create overlay for transparency
    overlay = frame.copy()
    alpha = 0.2  # transparency factor (0=transparent, 1=solid)

    for r in results:
        boxes = r.boxes
        for box in boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            confidence = float(box.conf[0])
            class_id = int(box.cls[0])
            label = f"{model.names[class_id]}: {confidence:.2f}"

            # Draw translucent highlight
            color = (0, 255, 0)  # green highlight
            cv2.rectangle(overlay, (x1, y1), (x2, y2), color, -1)  # filled

            # Draw normal rectangle border
            cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 1)
            cv2.putText(frame, label, (x1, y1-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)

    # Blend overlay with original frame
    cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)

    cv2.imshow("YOLOv8 Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()