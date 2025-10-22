# Image to WebP Converter

This Python script converts all supported image formats (including HEIC/HEIF) in a specified input folder to optimized WebP format, saving them to a designated output folder.

## Features

- Supports common image formats: JPG, JPEG, PNG, BMP, TIFF, TIF, HEIC, HEIF, WebP.
- Converts images to WebP for better web performance.
- Automatically creates an output folder if it doesn't exist.
- Customizable WebP quality setting.

## Setup Instructions

1.  **Install the required packages:**

    ```bash
    pip install -r requirements.txt
    ```

2.  **Place your images** (any supported format) into the input folder specified in the script.

3.  **Run the script:**

    ```bash
    python convert_to_webp.py
    ```

## Configuration

Open `convert_to_webp.py` and modify the `input_folder` and `output_folder` variables in the `if __name__ == "__main__":` block:

```python
if __name__ == "__main__":
    input_folder = r"E:\freelancing\tavistra\Tavistra\Products pictures\Denim clock\videos"         # Folder containing your images
    output_folder = os.path.join(input_folder, "converted images")   # Folder to save converted images
    convert_images_to_webp(input_folder, output_folder, quality=80)
```

-   `input_folder`: The path to the directory containing your original images.
-   `output_folder`: The path where the converted WebP images will be saved. By default, it creates a `converted images` subfolder within the `input_folder`.
-   `quality`: Adjust the `quality` parameter (0-100) in the `convert_images_to_webp` function call. `80` is recommended for a good balance between file size and quality.

## Example Usage

If your `input_folder` is `E:\freelancing\tavistra\Tavistra\Products pictures\Denim clock\videos` and it contains `image1.jpg` and `photo.heic`:

After running the script, a new folder `E:\freelancing\tavistra\Tavistra\Products pictures\Denim clock\videos\converted images` will be created (if it doesn't exist), containing `image1.webp` and `photo.webp`.
