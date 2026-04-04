import cv2
from ultralytics import YOLO

video_path = "Drone Flight – Steelcase Munich LINC.mp4"
cap = cv2.VideoCapture(video_path)

# Optional: start from specific second
start_time = 5
fps = cap.get(cv2.CAP_PROP_FPS)
cap.set(cv2.CAP_PROP_POS_FRAMES, start_time * fps)

# Load YOLOv8 pose model
model = YOLO("yolov8m-pose.pt")  # make sure you have pose weights

cv2.namedWindow("YOLOv8 Pose Detection", cv2.WINDOW_NORMAL)

# Define skeleton connections (COCO format)
skeleton = [
    (0, 1), (1, 2), (2, 3), (3, 4),      # right arm
    (0, 5), (5, 6), (6, 7), (7, 8),      # left arm
    (0, 9), (9, 10), (10, 11),           # right leg
    (0, 12), (12, 13), (13, 14),         # left leg
    (0, 15), (0, 16)                      # head
]

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    results = model(frame)

    overlay = frame.copy()
    alpha = 0.3  # transparency for bounding highlight

    for r in results:
        # Draw bounding box highlight if available
        if r.boxes is not None and len(r.boxes) > 0:
            for box in r.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(overlay, (x1, y1), (x2, y2), (0, 255, 0), -1)

        # Draw keypoints
        keypoints = r.keypoints.xy  # [num_people, num_keypoints, 2]
        for person_kps in keypoints:
            person_kps = person_kps.astype(int)
            # Draw keypoints
            for x, y in person_kps:
                cv2.circle(frame, (x, y), 4, (0, 0, 255), -1)
            # Draw skeleton lines
            for a, b in skeleton:
                pt1 = tuple(person_kps[a])
                pt2 = tuple(person_kps[b])
                cv2.line(frame, pt1, pt2, (255, 0, 0), 2)

    # Blend overlay for highlight
    cv2.addWeighted(overlay, alpha, frame, 1 - alpha, 0, frame)

    cv2.imshow("YOLOv8 Pose Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()