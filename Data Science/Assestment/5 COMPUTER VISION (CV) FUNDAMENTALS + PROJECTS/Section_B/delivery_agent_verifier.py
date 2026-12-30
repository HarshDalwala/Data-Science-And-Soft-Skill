"""Section B — Task 4: live face detection; not identity verification."""
import argparse
import cv2
from common import INPUTS, OUTPUTS, load_image, save_image, display_images

def load_cascade():
    detector = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    if detector.empty():
        raise RuntimeError("Could not load frontal face cascade.")
    return detector

def annotate(frame, detector, label="Agent Detected", return_count=False):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = detector.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=6, minSize=(80, 80))
    for x, y, w, h in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, label, (x, max(20, y-10)), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 255, 0), 2, cv2.LINE_AA)
    return (frame, len(faces)) if return_count else frame

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--demo-image", nargs="?", const=str(INPUTS / "sample_face.jpg"),
                        help="Run the optional offline face-detection demonstration instead of the webcam.")
    parser.add_argument("--no-gui", action="store_true", help="Skip windows in offline demo mode.")
    args = parser.parse_args(argv)
    detector = load_cascade()
    if args.demo_image:
        try:
            frame = load_image(args.demo_image)
            marked, count = annotate(frame, detector, label="Face Detected (Demo)", return_count=True)
            path = save_image(OUTPUTS / "face_demo_detected.jpg", marked)
            print("Section B — Task 4 | OFFLINE DEMO (not a webcam capture)")
            print(f"Faces detected: {count}")
            print(f"Saved: {path.name}")
            display_images({"Offline face detection demonstration": marked}, args.no_gui)
            return 0
        except (FileNotFoundError, OSError) as exc:
            print(f"Error: {exc}")
            return 1
    if args.no_gui:
        parser.error("--no-gui requires --demo-image; webcam task requires a desktop window.")
    cap = cv2.VideoCapture(0)
    try:
        if not cap.isOpened():
            print("Error: Webcam unavailable. Connect a camera and grant permission.")
            return 1
        print("Section B — Task 4 | Press s to save, q to quit.")
        cv2.namedWindow("Delivery Agent Verifier", cv2.WINDOW_NORMAL)
        while True:
            ok, frame = cap.read()
            if not ok:
                print("Error: Unable to read webcam frame.")
                return 1
            frame = annotate(frame, detector)
            cv2.imshow("Delivery Agent Verifier", frame)
            key = cv2.waitKey(1) & 0xFF
            if key == ord("s"):
                path = save_image(OUTPUTS / "agent_snapshot.jpg", frame)
                print(f"Saved: {path.name}")
            elif key == ord("q"):
                return 0
    finally:
        cap.release()
        # In a headless environment no window may have been created.
        try:
            cv2.destroyAllWindows()
        except cv2.error:
            pass

if __name__ == "__main__":
    raise SystemExit(main())
