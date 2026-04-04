import cv2
from ultralytics import YOLO

# Image path
width =950
height = 600
image_path = "alexzender.jpg"

# Read image
frame = cv2.imread(image_path)
frame = cv2.resize(frame, (width, height))

# Load YOLOv8 model
model = YOLO("yolov8m.pt")

# Run detection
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

# Show image
cv2.imshow("YOLOv8 Detection", frame)

cv2.waitKey(0)
cv2.destroyAllWindows()