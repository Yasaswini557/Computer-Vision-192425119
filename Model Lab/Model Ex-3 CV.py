import cv2
import numpy as np

# Read grayscale image
img = cv2.imread('image.jpg', 0)

if img is None:
    print("Image not found")
else:
    # Convert into binary image
    _, binary = cv2.threshold(
        img, 127, 255, cv2.THRESH_BINARY)

    # Create kernel
    kernel = np.ones((5, 5), np.uint8)

    # Apply dilation
    dilated = cv2.dilate(
        binary, kernel, iterations=1)

    # Display images
    cv2.imshow("Original Image", binary)
    cv2.imshow("Dilated Image", dilated)

    # Save output
    cv2.imwrite("dilated.jpg", dilated)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("Dilation completed successfully")
