# Coteab-EasyOCR-Hosting
Coteab OCR Server — Host this on Wispbyte (free hosting btw)

## Setup:
  1. Connect this repo to Wispbyte (they should have "Github" option for this one)
  2. Run this command on your Wispbyte server terminal: uvicorn easy_ocr_hosting:app --host 0.0.0.0 --port 10000

> requirements.txt contents:
  easyocr
  fastapi
  uvicorn[standard]
  python-multipart
  opencv-python-headless
  numpy

