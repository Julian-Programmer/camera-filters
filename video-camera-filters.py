import cv2
import sys
import numpy


PREVIEW = 0
BLUR = 1
FEATURES = 2
CANNY = 3

feature_params = dict(maxCorners = 500, qualityLevel = 0.2, minDistance = 15, blockSize = 9)

s = 0
if len(sys.argv) > 1:
    s = int(sys.argv[1]) if sys.argv[1].isdigit() else sys.argv[1]

image_filter = PREVIEW
alive = True

window_name = 'Camera Filters'
cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
result = None

source = cv2.VideoCapture(s)

while alive:
    has_frame, frame = source.read()
    if not has_frame:
        break
    
    frame = cv2.flip(frame, 1)


    if image_filter == PREVIEW:
        result = frame
    elif image_filter == CANNY:
        result = cv2.Canny(frame, 100, 150)
    elif image_filter == BLUR:
        result = cv2.blur(frame, (13, 13))
    elif image_filter == FEATURES:
        result = frame
        frame_gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        corners = cv2.goodFeaturesToTrack(frame_gray, **feature_params)
        if corners is not None:
            for x, y in numpy.float32(corners).reshape(-1, 2):
                cv2.circle(result, (int(x), int(y)), 10, (0, 255, 0), 1)
    
    cv2.imshow(window_name, result)

    key = cv2.waitKey(1)

    if key == 27:
        alive = False
    elif key == ord('c') or key == ord('C'):
        image_filter = CANNY
    elif key == ord('b') or key == ord('B'):
        image_filter = BLUR
    elif key == ord('p') or key == ord('P'):
        image_filter = PREVIEW
    elif key == ord('f') or key == ord('F'):
        image_filter = FEATURES
    elif key == ord('q') or key == ord('Q'):
        break

source.release()
cv2.destroyWindow(window_name)