from PIL import Image
import os

def zip_to_maestro_image(zip_path):
    # Read the ZIP file as bytes
    with open(zip_path, "rb") as f:
        data = f.read()

    # Get the original file name (without extension)
    base_name = os.path.splitext(os.path.basename(zip_path))[0]
    output_file = f"{base_name}.png"

    # Check if file is <= 500MB (524,288,000 bytes)
    if len(data) > 524_288_000:
        raise ValueError("File too large. Must be ≤ 500MB.")

    # Calculate required image size (1 byte per pixel)
    total_bytes = len(data)
    size = int(total_bytes ** 0.5) + 1  # Make square image

    # Pad data to fit square
    padded_length = size * size
    padded_data = data + bytes([0] * (padded_length - total_bytes))

    # Create grayscale image (1 byte per pixel)
    img = Image.frombytes('L', (size, size), padded_data)
    img.save(output_file)
    print(f"Saved: {output_file} ({size}x{size}px, original size: {total_bytes} bytes)")

if __name__ == "__main__":
    zip_to_maestro_image("host_panel.zip")
