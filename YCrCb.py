from typing import Union
import cv2


def run_bgr_to_ycrcb_stream(
    video_source: Union[int, str] = 0,
    window_name: str = "Frame (BGR to YCrCb)",
) -> None:
    """Capture video from a webcam or file, convert BGR frames to YCrCb, and display them."""
    cap = cv2.VideoCapture(video_source)

    if not cap.isOpened():
        raise RuntimeError(
            f"Could not open video source '{video_source}'. "
            "Set 'VIDEO_SOURCE' to a valid webcam index (e.g., 0, 1) or video file path (e.g., 'your_video.mp4')."
        )

    print(f"Streaming '{video_source}' in YCrCb mode. Press 'e' in the video window to quit.")

    try:
        while True:
            ret, frame = cap.read()
            if not ret or frame is None:
                print("End of stream or unable to read frame. Exiting.")
                break

            ycrcb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2YCrCb)
            cv2.imshow(window_name, ycrcb_frame)

            if (cv2.waitKey(1) & 0xFF) == ord("e"):
                break
    finally:
        cap.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    # Replace 0 with another camera index (e.g., 1) or a video file path (e.g., "your_video.mp4").
    VIDEO_SOURCE = 0
    run_bgr_to_ycrcb_stream(video_source=VIDEO_SOURCE, window_name="Frame (BGR to YCrCb)")
