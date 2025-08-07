from rembg import remove
from PIL import Image

# Load the image
input_path = r"C:/Users/aadit/Documents/vikrant/22.png"
output_path = "C:/Users/aadit/Documents/vikrant/image_no_bg21.png"

# Open the image
image = Image.open(input_path)

# Remove background
image_no_bg = remove(image)

# Save the processed image
image_no_bg.save(output_path, format="PNG")

# Return the output path
output_path
