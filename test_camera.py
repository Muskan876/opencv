import cv2
import time
import sys

def test_index(i, wait_show=False):
    # Use DirectShow backend on Windows which often works better
    try:
        cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
    except Exception:
        cap = cv2.VideoCapture(i)
    if not cap.isOpened():
        return False
    ret, frame = cap.read()
    if wait_show and ret:
        cv2.imshow(f"camera_{i}", frame)
        cv2.waitKey(1000)
        cv2.destroyAllWindows()
    cap.release()
    return ret

if __name__ == '__main__':
    show = len(sys.argv) > 1 and sys.argv[1].lower() == 'show'
    live = len(sys.argv) > 1 and sys.argv[1].lower() == 'live'
    print("OpenCV version:", cv2.__version__)
    if show:
        print("Running live test; windows will appear for the first working index.")
        for i in range(0, 5):
            print(f"Testing camera index {i}... ", end="")
            ok = test_index(i, wait_show=True)
            print("OK" if ok else "FAILED")
            if ok:
                break
    else:
        for i in range(0, 5):
            print(f"Testing camera index {i}... ", end="")
            ok = test_index(i)
            print("OK" if ok else "FAILED")

    if live:
        print("Starting continuous live view. Press 'q' in the window to quit.")
        for i in range(0, 5):
            try:
                cap = cv2.VideoCapture(i, cv2.CAP_DSHOW)
            except Exception:
                cap = cv2.VideoCapture(i)
            if not cap.isOpened():
                cap.release()
                continue
            while True:
                ret, frame = cap.read()
                if not ret:
                    break
                cv2.imshow(f"camera_live_{i}", frame)
                if cv2.waitKey(1) & 0xFF == ord('q'):
                    break
            cap.release()
            cv2.destroyAllWindows()
            break

    print("\nTo run the quick live test (show first frame), execute:\n    python test_camera.py show")
    print("If none succeed: close other apps using the camera, check Windows Camera privacy settings, and try the Camera app to verify the device.")
