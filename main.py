import os
import cv2
import numpy as np


def generate_synthetic_image(filename="sample.png"):
    """Generates a tiny synthetic test image with a gradient and shapes."""
    img = np.zeros((100, 100), dtype=np.uint8)
    # Add a smooth vertical gradient
    for y in range(100):
        img[y, :] = int(y * 2.5)
    # Add a bright square in the middle
    img[30:70, 30:70] = 240
    cv2.imwrite(filename, img)
    return filename


def main():
    image_path = "sample.png"

    # Ensure a sample image exists
    if not os.path.exists(image_path):
        print(f"Generating synthetic test image: {image_path}")
        generate_synthetic_image(image_path)

    # Load the static image
    print(f"Loading image: {image_path}")
    img_bgr = cv2.imread(image_path)
    if img_bgr is None:
        raise FileNotFoundError(f"Could not load image from {image_path}")

    # Convert to grayscale
    gray = cv2.cvtColor(img_bgr, cv2.COLOR_BGR2GRAY)

    # Calculate global median intensity
    global_median = np.median(gray)
    print(f"Global median intensity: {global_median}")

    # Calculate percentage of pixels strictly greater than the median
    total_pixels = gray.size
    pixels_greater = np.sum(gray > global_median)
    percentage = (pixels_greater / total_pixels) * 100.0

    print(f"Total pixels: {total_pixels}")
    print(f"Pixels strictly greater than median: {pixels_greater}")
    print(f"Percentage: {percentage:.2f}%")

    # Save a visual report or processed output safely (headless compatible)
    # Visualizing pixels strictly greater than the median as a binary mask
    mask = (gray > global_median).astype(np.uint8) * 255
    output_path = "output_mask.png"
    cv2.imwrite(output_path, mask)
    print(f"Saved visualization mask to {output_path}")


if __name__ == "__main__":
    main()