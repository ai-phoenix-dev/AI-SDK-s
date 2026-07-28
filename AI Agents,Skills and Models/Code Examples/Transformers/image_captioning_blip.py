# Image Captioning with BLIP (Salesforce)
# Model: Salesforce/blip-image-captioning-base (transformer vision-language model)
# Docs: https://huggingface.co/Salesforce/blip-image-captioning-base
#
# Install dependencies:
#   pip install transformers pillow torch
#
# Usage:
#   Set img_path to your image file, then run:
#   python image_captioning_blip.py

from PIL import Image
from transformers import AutoProcessor, BlipForConditionalGeneration

MODEL_ID = "Salesforce/blip-image-captioning-base"

processor = AutoProcessor.from_pretrained(MODEL_ID)
model = BlipForConditionalGeneration.from_pretrained(MODEL_ID)

img_path = "mine.jpg"
image = Image.open(img_path).convert("RGB")

# Optional text prefix to guide the caption style
prompt = "the image of"
inputs = processor(images=image, text=prompt, return_tensors="pt")

outputs = model.generate(**inputs, max_length=50)
caption = processor.decode(outputs[0], skip_special_tokens=True)

print(caption)
