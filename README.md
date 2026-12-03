# BGR-to-YCrCb Webcam Stream

A Python script using **OpenCV** that captures real-time video from a webcam or video file, converts each BGR frame into **YCrCb** luma-chroma space (`cv2.COLOR_BGR2YCrCb`), and displays the result in a window until exited.

## Features
- **Luma-Chroma (`YCrCb`) Conversion:** Converts incoming BGR frames into luminance (`Y`) and chrominance (`Cr`, `Cb`) channels via `cv2.cvtColor(..., cv2.COLOR_BGR2YCrCb)`.
- **Configurable Video Source:** Supports a camera index (`0` by default) or a video file path via `VIDEO_SOURCE`.
- **Safe Cleanup:** Checks stream readiness and frame reads, and releases the camera and OpenCV windows when pressing `e` or reaching the end of a file.
## Result

<div align="center">
<img src="Result/input.jpg" width="175">
<img src="Result/input_cb.png" width="175">
<img src="Result/input_cr.png" width="175">
<img src="Result/input_y.png" width="175">
<img src="Result/input_ycrcb.png" width="175">
</div>

## Prerequisites
- **Python 3.8+**
- **OpenCV (`opencv-python`)**:
  ```bash
  pip install opencv-python
