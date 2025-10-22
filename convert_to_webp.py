import os 
from PIL import Image 
import pillow_heif  # required to handle HEIC/HEIF formats 

# Register HEIF/HEIC plugin with Pillow 
pillow_heif.register_heif_opener() 

def convert_images_to_webp(input_folder, output_folder=None, quality=80): 
    """ 
    Converts all supported images in the input folder to WebP format. 
    
    Args: 
        input_folder (str): Path to the folder containing images. 
        output_folder (str): Path to save converted images (default: same as input). 
        quality (int): WebP quality (0–100). 80 is a good balance for web use. 
    """ 
    if output_folder is None: 
        output_folder = input_folder 

    os.makedirs(output_folder, exist_ok=True) 

    # Supported image formats 
    supported_formats = ( 
        ".jpg", ".jpeg", ".png", ".bmp", ".tiff", ".tif", 
        ".heic", ".heif", ".webp" 
    ) 

    for filename in os.listdir(input_folder): 
        if filename.lower().endswith(supported_formats): 
            input_path = os.path.join(input_folder, filename) 
            output_name = os.path.splitext(filename)[0] + ".webp" 
            output_path = os.path.join(output_folder, output_name) 

            try: 
                with Image.open(input_path) as img: 
                    img.convert("RGB").save(output_path, "webp", quality=quality, optimize=True) 
                    print(f"✅ Converted: {filename} → {output_name}") 
            except Exception as e: 
                print(f"❌ Error converting {filename}: {e}") 

    print("\n🎉 Conversion complete! All images saved to:", os.path.abspath(output_folder)) 


# Example usage 
if __name__ == "__main__": 
    input_folder = r"E:\freelancing\tavistra\Products pictures\CPU processor keychain\Ankit"         # Folder containing your images 
    output_folder = os.path.join(input_folder, "converted images")   # Folder to save converted images 
    convert_images_to_webp(input_folder, output_folder, quality=80)
