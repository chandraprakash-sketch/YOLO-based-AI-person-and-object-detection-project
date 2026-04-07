import cv2
from ultralytics import YOLO

# ================= LOAD MODEL =================
model = YOLO("yolov8s.pt")

# ================= FAST CAMERA START =================
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)   # DirectShow = faster startup

cap.set(cv2.CAP_PROP_FRAME_WIDTH,640)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT,480)
cap.set(cv2.CAP_PROP_BUFFERSIZE,1)

cv2.namedWindow("Person & Object Detector", cv2.WINDOW_NORMAL)

if not cap.isOpened():
    print("Camera not opened")
    exit()

# -------- CAMERA WARMUP (important for fast popup) --------
for _ in range(10):
    cap.read()

# ================= SETTINGS =================
PERSON_CONF = 0.55
OBJECT_CONF = 0.45
MIN_AREA = 5000
FRAME_SKIP = 2

frame_count = 0
last_boxes = []
person_count = 0
object_count = 0

# ================= MAIN LOOP =================
while True:

    ret, frame = cap.read()
    if not ret:
        break

    frame_count += 1

    # ---------- RUN YOLO ----------
    if frame_count % FRAME_SKIP == 0:

        results = model(frame, imgsz=640, conf=0.30, verbose=False)

        last_boxes = []
        person_count = 0
        object_count = 0

        for r in results:

            for box in r.boxes:

                cls_id = int(box.cls[0])
                label = model.names[cls_id]
                conf = float(box.conf[0])

                x1,y1,x2,y2 = map(int,box.xyxy[0])
                area = (x2-x1)*(y2-y1)

                if area < MIN_AREA:
                    continue

                # -------- PERSON --------
                if label == "person" and conf > PERSON_CONF:

                    person_count += 1
                    text = "Person"
                    color = (0,255,0)

                # -------- OBJECT --------
                elif label != "person" and conf > OBJECT_CONF:

                    object_count += 1
                    text = "Object"
                    color = (255,0,0)

                else:
                    continue

                last_boxes.append((x1,y1,x2,y2,text,color))

    # ---------- DRAW BOXES ----------
    for x1,y1,x2,y2,text,color in last_boxes:

        cv2.rectangle(frame,(x1,y1),(x2,y2),color,2)

        cv2.putText(
            frame,
            text,
            (x1,y1-6),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            color,
            2
        )

    # ---------- DISPLAY COUNTS ----------
    cv2.putText(frame,f"People: {person_count}",(20,40),
                cv2.FONT_HERSHEY_SIMPLEX,1,(0,255,0),2)

    cv2.putText(frame,f"Objects: {object_count}",(20,80),
                cv2.FONT_HERSHEY_SIMPLEX,1,(255,0,0),2)

    cv2.imshow("Person & Object Detector", frame)

    if cv2.waitKey(1) & 0xFF in [27, ord('q')]:
        break

# ================= CLEANUP =================
cap.release()
cv2.destroyAllWindows()