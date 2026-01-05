import numpy as np
import argparse
import cv2 as cv
import tkinter as tk

class imagePlayground:
    def __init__(self, width=None, height=None, image=None, channels=3):
        self.width = width
        self.height = height
        self.image = image
        self.channels = channels
        self.resized = False
        self.resizedImageDimensions = None
        self.currentImage = None
        self.currentImageDimensions = None

    def createScreen(self):
        if self.width is None or self.height is None:
            root = tk.Tk()
            self.width = root.winfo_screenwidth()
            self.height = root.winfo_screenheight()
            root.destroy()
        if self.image is None:
            self.currentImage = np.zeros((self.height, self.width, self.channels), dtype=np.uint8)
            self.currentImageDimensions = self.currentImage.shape
            return self.currentImage
        else:
            if self.image.shape[0] > self.height or self.image.shape[1] > self.width:
                self.resized = True
                (img_h, img_w) = self.image.shape[:2]
                scale_w = self.width / float(img_w)
                scale_h = self.height / float(img_h)
                scale = min(scale_w, scale_h) 
                new_width = int(img_w * scale)
                new_height = int(img_h * scale)
                resized = cv.resize(self.image, (new_width, new_height), interpolation=cv.INTER_AREA)
                self.currentImage = resized
                self.currentImageDimensions = resized.shape
            else:
                self.resized = False
                self.currentImage = self.image.copy()
                self.currentImageDimensions = self.image.shape
        return self.currentImage
    
    def showCurrentImage(self):
        cv.imshow("Image", self.currentImage)

    def resetCanvas(self):
        self.currentImage = self.image.copy()
        self.currentImageDimensions = self.image.shape

    def cropCenter(self):
        x1 = 0 + int(self.currentImageDimensions[1] * 0.20)
        y1 = 0 + int(self.currentImageDimensions[0] * 0.20)
        x2 = int(self.currentImageDimensions[1]) - int(self.currentImageDimensions[1] * 0.20)
        y2 = int(self.currentImageDimensions[0]) - int(self.currentImageDimensions[0] * 0.20)
        cropped = self.currentImage[y1:y2, x1:x2]
        self.currentImage = cropped
        self.currentImageDimensions = cropped.shape

    def move(self, direction="up"):
        if direction == "up":
            self.currentImage = translate(self.currentImage, 0, self.currentImageDimensions[0]*-0.1)
        elif direction == "down":
            self.currentImage = translate(self.currentImage, 0, self.currentImageDimensions[0]*0.1)
        elif direction == "left":
            self.currentImage = translate(self.currentImage, self.currentImageDimensions[0]*-0.1, 0)
        elif direction == "right":
            self.currentImage = translate(self.currentImage, self.currentImageDimensions[0]*0.1, 0)

    def rotate(self, direction="right"):
        if direction == "right":
            self.currentImage = rotate(self.currentImage, 15)
        elif direction == "left":
            self.currentImage = rotate(self.currentImage, -15)

    def resize(self, scale=None, width=None, height=None):
        if scale is not None:
            # Resize by scale factor (e.g., 1.5 for 150%, 0.5 for 50%)
            (h, w) = self.currentImage.shape[:2]
            new_width = int(w * scale)
            new_height = int(h * scale)
            resized = cv.resize(self.currentImage, (new_width, new_height), interpolation=cv.INTER_AREA)
            self.currentImage = resized
            self.currentImageDimensions = resized.shape
        elif width is not None or height is not None:
            # Resize to specific width or height
            resized = resize(self.currentImage, width=width, height=height)
            self.currentImage = resized
            self.currentImageDimensions = resized.shape

    def flip(self, direction="horizontal"):
        if direction == "horizontal":
            # Flip horizontally (around vertical axis)
            flipped = flip(self.currentImage, flip_code=1)
        elif direction == "vertical":
            # Flip vertically (around horizontal axis)
            flipped = flip(self.currentImage, flip_code=0)
        elif direction == "both":
            # Flip both horizontally and vertically
            flipped = flip(self.currentImage, flip_code=-1)
        self.currentImage = flipped
        self.currentImageDimensions = flipped.shape

def translate(image, x, y):
    M = np.float32([(1, 0, x), (0, 1, y)])
    shifted = cv.warpAffine(image, M, (image.shape[1], image.shape[0]))
    return shifted

def rotate(image, angle, center=None, scale=1.0):
    (h, w) = image.shape[:2]
    if center is None:
        center = (w // 2, h // 2)
    M = cv.getRotationMatrix2D(center, angle, scale)
    rotated = cv.warpAffine(image, M, (w, h))
    return rotated

def resize(image, width=None, height=None, inter=cv.INTER_AREA):
    dim = None
    (h, w) = image.shape[:2]
    if width is None and height is None:
        return image
    if width is None:
        r = height / float(h)
        dim = (int(w * r), height)
    else:
        r = width / float(w)
        dim = (width, int(h * r))
    resized = cv.resize(image, dim, interpolation=inter)
    return resized

def flip(image, flip_code=0):
    flipped = cv.flip(image, flip_code)
    return flipped

def crop(image, x, y, width, height):
    cropped = image[y:y+height, x:x+width]
    return cropped

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("-i", "--image", required=True, help="Path to the image")
    args = vars(ap.parse_args())

    orgImage = cv.imread(args["image"])
    ip = imagePlayground(image=orgImage)
    ip.createScreen()
    
    print("Controls:")
    print("Arrow keys or WASD: Move image")
    print("R/r: Rotate +15° | E/e: Rotate -15°")
    print("+/-: Zoom in/out")
    print("H/h: Flip horizontally | V/v: Flip vertically")
    print("C/c: Crop center")
    print("0: Reset to original | Q/q: Quit")
    
    while True:
        ip.showCurrentImage()
        # Use waitKeyEx for better extended key support on Windows
        try:
            key_code = cv.waitKeyEx(1)
        except:
            key_code = cv.waitKey(1)
        
        if key_code == -1:
            continue
            
        key = key_code & 0xFF
        
        # Arrow keys detection - check full key_code first (Windows extended keys)
        if key_code == 2490368 or key_code == 82:  # Up arrow
            ip.move("up")
        elif key_code == 2621440 or key_code == 84:  # Down arrow
            ip.move("down")
        elif key_code == 2424832 or key_code == 81:  # Left arrow
            ip.move("left")
        elif key_code == 2555904 or key_code == 83:  # Right arrow
            ip.move("right")
        # WASD keys as alternative
        elif key == ord("w") or key == ord("W"):
            ip.move("up")
        elif key == ord("s") or key == ord("S"):
            ip.move("down")
        elif key == ord("a") or key == ord("A"):
            ip.move("left")
        elif key == ord("d") or key == ord("D"):
            ip.move("right")
        # Regular keys
        elif key == ord("r") or key == ord("R"):
            ip.rotate("right")
        elif key == ord("e") or key == ord("E"):
            ip.rotate("left")
        elif key == ord("+") or key == ord("="):
            ip.resize(scale=1.1)  # Zoom in by 10%
        elif key == ord("-") or key == ord("_"):
            ip.resize(scale=0.9)  # Zoom out by 10%
        elif key == ord("h") or key == ord("H"):
            ip.flip("horizontal")
        elif key == ord("v") or key == ord("V"):
            ip.flip("vertical")
        elif key == ord("c") or key == ord("C"):
            ip.cropCenter()
        elif key == ord("0"):
            ip.resetCanvas()
        elif key == ord("q") or key == ord("Q"):
            break
    
    cv.destroyAllWindows()