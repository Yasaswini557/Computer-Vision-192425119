import cv2
import numpy as np

# Read image
img = cv2.imread('image.jpg')

if img is None:
    print("Image not found")
else:
    # Get image dimensions
    rows, cols = img.shape[:2]

    # Original control points
    pts1 = np.float32([
        [50, 50],
        [200, 50],
        [50, 200]
    ])

    # Destination control points
    pts2 = np.float32([
        [10, 100],
        [200, 50],
        [100, 250]
    ])

    # Calculate transformation matrix
    M = cv2.getAffineTransform(pts1, pts2)

    # Apply affine transformation
    result = cv2.warpAffine(
        img, M, (cols, rows))

    # Display images
    cv2.imshow("Original Image", img)
    cv2.imshow("Affine Transformation", result)

    cv2.waitKey(0)
    cv2.destroyAllWindows()

    print("Affine transformation completed")
