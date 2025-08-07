from PIL import Image
import os

def maestro_image_to_zip(image_path):
    # Load image and ensure it's in grayscale mode
    img = Image.open(image_path).convert("L")

    # Get the raw byte data from the image
    data = img.tobytes()

    # Get base name for the output file
    base_name = os.path.splitext(os.path.basename(image_path))[0]
    output_file = f"{base_name}_restored.zip"

    # Trim trailing zeros (used for padding)
    trimmed_data = data.rstrip(b'\x00')

    # Write back to ZIP file
    with open(output_file, "wb") as f:
        f.write(trimmed_data)

    print(f"✅ Restored: {output_file} ({len(trimmed_data)} bytes)")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python maestro_decoder.py <image.png>")
        exit(1)

    maestro_image_to_zip(sys.argv[1])
