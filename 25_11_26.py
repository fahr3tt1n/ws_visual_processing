import cv2 from ultralytics import YOLO model= YOLO("yolo11n.pt") video= input("choose a video (1-3):") if video == "1": video_path = "dogfight.mp4" elif video == "2": video_path = "2.mp4" elif video == "3": video_path = "1.mp4" else: print("Invalid input") exit()

cap = cv2.VideoCapture(video_path)

if cap.isOpened() == False: print("Error opening video stream or file")

Yellow = (0,255,255) Green = (0,255,0) Red= (0,0,255) Line_Thickness = 3

while True: ret, frame = cap.read() if not ret: break

H , W = frame.shape[:2]

yellow_x1 = int(W*0.25)
yellow_x2 = int(W*0.75)
yellow_y1 = int(H*0.10)
yellow_y2 = int(H*0.90)

cv2.rectangle(frame, (yellow_x1, yellow_y1), (yellow_x2,yellow_y2), Yellow, Line_Thickness)

results = model.track(frame, persist=True, classes=[4], conf=0.20, verbose= False)

boxes, tracks_ids = [], []
if results[0].boxes is not None and len(results[0].boxes)>0:
    boxes = results[0].boxes.xyxy.cpu().numpy()
    tracks_ids=(
        results[0].boxes.id.int().cpu().tolist()
        if results[0].boxes.id is not None else [None]* len(boxes)
    )

for box, track_id in zip(boxes,tracks_ids):
    x1, y1, x2, y2 = map(int, box)
    center_x = (x1 + x2) // 2
    center_y = (y1 + y2) // 2
    bbox_w = x2-x1
    bbox_h = y2-y1

    width_ratio = bbox_w / W
    height_ratio = bbox_h / H

    size_valid = (width_ratio >= 0.05) or (height_ratio >= 0.05)
    center_inside = ( yellow_x1 <= center_x <= yellow_x2) and (yellow_y1 <= center_y <= yellow_y2)

    if size_valid and center_inside:
        color = Red
        status_text = "Locked"
    else:
        color = Green
        status_text="outside/ too small"

    cv2.rectangle(frame, (x1,y1),(x2,y2), color, Line_Thickness)
    cv2.circle(frame, (center_x, center_y), 4, color, -1),

    id_str =f"ID: {track_id}" if track_id is not None else""
    label = f"{id_str}W:{width_ratio*100:.1f}% H:{height_ratio*100:.1f}% | {status_text}"
    cv2.putText(
        frame,
        label,
        (x1,max(y1-10,20)),
        cv2.
        FONT_HERSHEY_COMPLEX,
        0.55,
        color,
        2
    )

# cv2.namedWindow("TEKNOFEST FIGHTER TARGET TRACKING", cv2.WINDOW_NORMAL)

cv2.imshow("TEKNOFEST FIGHTER TARGET TRACKING",frame)
if cv2.waitKey(1) & 0xFF == ord("q"):
    break
