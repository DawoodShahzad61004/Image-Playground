# Image Playground

An interactive image manipulation tool built with OpenCV and Python that allows you to transform and manipulate images in real-time using keyboard controls.

## Features

- **Real-time Image Manipulation**: Transform images interactively with keyboard controls
- **Auto-resizing**: Automatically resizes large images to fit your screen
- **Image Transformations**:
  - Translation (move image in any direction)
  - Rotation (clockwise and counterclockwise)
  - Resizing (zoom in/out)
  - Flipping (horizontal and vertical)
  - Cropping (center crop with 20% margin)
- **Reset Functionality**: Restore image to original state at any time
- **Cross-platform Support**: Works on Windows, Linux, and macOS

## Requirements

- Python 3.6 or higher
- OpenCV (`cv2`)
- NumPy
- Tkinter (usually included with Python)

## Installation

1. Install the required packages:

```bash
pip install opencv-python numpy
```

Note: Tkinter is typically included with Python installations. If you encounter issues, install it separately:
- **Ubuntu/Debian**: `sudo apt-get install python3-tk`
- **macOS**: Usually pre-installed
- **Windows**: Usually pre-installed

## Usage

### Basic Usage

Run the script with an image file:

```bash
python image_playground.py --image path/to/your/image.jpg
```

Or using the short form:

```bash
python image_playground.py -i path/to/your/image.jpg
```

### Supported Image Formats

The script supports all image formats that OpenCV can read, including:
- JPEG (.jpg, .jpeg)
- PNG (.png)
- BMP (.bmp)
- TIFF (.tiff, .tif)
- And more...

## Keyboard Controls

### Movement
- **Arrow Keys** or **W/A/S/D**: Move the image
  - ↑ / **W**: Move up (10% of image height)
  - ↓ / **S**: Move down (10% of image height)
  - ← / **A**: Move left (10% of image width)
  - → / **D**: Move right (10% of image width)

### Rotation
- **R**: Rotate clockwise by 15°
- **E**: Rotate counterclockwise by 15°

### Zoom
- **+** or **=**: Zoom in (10% increase)
- **-** or **_**: Zoom out (10% decrease)

### Flipping
- **H**: Flip horizontally
- **V**: Flip vertically

### Cropping
- **C**: Crop center (removes 20% margin from all sides)

### Reset & Quit
- **0**: Reset image to original state
- **Q**: Quit the application

## Class API

### `imagePlayground`

The main class for image manipulation.

#### Initialization

```python
ip = imagePlayground(width=None, height=None, image=None, channels=3)
```

**Parameters:**
- `width`: Screen width (auto-detected if None)
- `height`: Screen height (auto-detected if None)
- `image`: NumPy array of the image (BGR format)
- `channels`: Number of color channels (default: 3 for RGB)

#### Methods

- `createScreen()`: Initialize the display and prepare the image
- `showCurrentImage()`: Display the current image in a window
- `move(direction)`: Move the image (directions: "up", "down", "left", "right")
- `rotate(direction)`: Rotate the image (directions: "right", "left")
- `resize(scale=None, width=None, height=None)`: Resize the image
- `flip(direction)`: Flip the image (directions: "horizontal", "vertical", "both")
- `cropCenter()`: Crop 20% from all sides of the image
- `resetCanvas()`: Reset the image to its original state

## Examples

### Example 1: Basic Usage

```bash
python image_playground.py -i photo.jpg
```

### Example 2: Programmatic Usage

```python
import cv2
from image_playground import imagePlayground

# Load an image
img = cv2.imread("photo.jpg")

# Create playground instance
ip = imagePlayground(image=img)
ip.createScreen()

# Apply transformations
ip.rotate("right")
ip.resize(scale=1.5)
ip.flip("horizontal")

# Display
ip.showCurrentImage()
cv2.waitKey(0)
cv2.destroyAllWindows()
```

## How It Works

1. **Image Loading**: The script loads your image using OpenCV
2. **Auto-sizing**: If the image is larger than your screen, it's automatically resized to fit while maintaining aspect ratio
3. **Interactive Loop**: The script enters a loop that:
   - Displays the current image
   - Waits for keyboard input
   - Applies the corresponding transformation
   - Updates the display

## Notes

- The image window must be in focus for keyboard controls to work
- All transformations are applied to the current state of the image
- The original image is preserved internally, allowing you to reset at any time
- Large images are automatically scaled down to fit your screen on first load
- Arrow key detection uses `cv.waitKeyEx()` for better Windows compatibility

## Troubleshooting

### Arrow Keys Not Working
- Make sure the image window is in focus (click on it)
- Use WASD keys as an alternative
- On some systems, arrow keys may require the window to be active

### Image Not Displaying
- Check that the image path is correct
- Ensure the image file exists and is readable
- Verify OpenCV is properly installed: `python -c "import cv2; print(cv2.__version__)"`

### Import Errors
- Ensure all dependencies are installed: `pip install opencv-python numpy`
- For Tkinter issues, install the appropriate package for your system

## License

This project is open source and available for personal and educational use.

## Contributing

Feel free to submit issues, fork the repository, and create pull requests for any improvements.

