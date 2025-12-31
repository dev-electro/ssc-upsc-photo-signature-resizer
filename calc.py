# Simple Aspect Ratio Calculator
def calculate_ratio(width, height):
    """
    Calculates the aspect ratio of an image.
    """
    if height == 0:
        return 0
    return width / height

if __name__ == "__main__":
    print("SSC Photo Resizer Utility Logic")
    print("-------------------------------")
    print("Use the web version at DocSet.in for actual image processing.")
    
    # Example usage
    w = 350
    h = 450
    print(f"Aspect Ratio for {w}x{h}: {calculate_ratio(w, h):.2f}")
