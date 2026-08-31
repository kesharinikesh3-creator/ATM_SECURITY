import cv2


def get_video_stream(camera_source=0):
    cap = cv2.VideoCapture(camera_source, cv2.CAP_DSHOW)

    if not cap.isOpened():
        raise ValueError(f"Unable to open camera source {camera_source}")

    # Set camera resolution
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    return cap