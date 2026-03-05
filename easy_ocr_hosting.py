"""
Coteab OCR Server — Host this on Wispbyte (free hosting btw)

Setup:
  1. Connect this repo to Wispbyte (they should have "Github" option for this one)
  2. Set start command: uvicorn easy_ocr_hosting:app --host 0.0.0.0 --port 10000

requirements.txt contents:
  easyocr
  fastapi
  uvicorn[standard]
  python-multipart
  opencv-python-headless
  numpy
"""

from fastapi import FastAPI, UploadFile, File
from fastapi.responses import JSONResponse
import easyocr
import numpy as np
import cv2
import time

app = FastAPI(title="Coteab OCR Server")

# Load EasyOCR model once at startup (same as _get_easyocr_reader in mixin_actions.py)
print("[OCR Server] Loading EasyOCR model...")
reader = easyocr.Reader(["en"], gpu=False, verbose=False)
print("[OCR Server] EasyOCR model loaded!")


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/ocr")
async def ocr(file: UploadFile = File(...)):
    start = time.time()
    try:
        image_bytes = await file.read()
        nparr = np.frombuffer(image_bytes, np.uint8)
        image = cv2.imdecode(nparr, cv2.IMREAD_COLOR)

        if image is None:
            return JSONResponse(status_code=400, content={"error": "Invalid image"})

        # Same reading style as extract_text_with_easyocr in mixin_actions.py
        text_parts = reader.readtext(image, detail=0, paragraph=False)

        if text_parts:
            result = " ".join([str(t).strip() for t in text_parts if str(t).strip()]).strip()
        else:
            result = ""

        elapsed = round((time.time() - start) * 1000)
        return {"text": result, "ms": elapsed}

    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})
