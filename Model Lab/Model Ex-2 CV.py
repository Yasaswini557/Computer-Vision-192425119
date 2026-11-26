import cv2

# Read video
cap = cv2.VideoCapture('input.mp4')
frames = []

# Store video frames
while True:
    ret, frame = cap.read()

    if not ret:
        break

    frames.append(frame)

cap.release()

if len(frames) == 0:
    print("Video not found")
else:
    # Get video dimensions
    height, width = frames[0].shape[:2]

    # Create output video
    out = cv2.VideoWriter(
        'reversed.mp4',
        cv2.VideoWriter_fourcc(*'mp4v'),
        20, (width, height))

    # Reverse frames
    for frame in frames[::-1]:
        out.write(frame)

    out.release()

    # Display reversed video
    cap = cv2.VideoCapture('reversed.mp4')

    while True:
        ret, frame = cap.read()

        if not ret:
            break

        cv2.imshow("Reversed Video", frame)

        if cv2.waitKey(50) == 27:
            break

    cap.release()
    cv2.destroyAllWindows()

    print("Video reversed successfully")
