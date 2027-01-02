"""Local image captioning website using pretrained Salesforce BLIP."""
import os
from io import BytesIO
from threading import Lock
from flask import Flask, jsonify, render_template, request
from PIL import Image, ImageOps, UnidentifiedImageError

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 10 * 1024 * 1024
MODEL_ID = 'Salesforce/blip-image-captioning-base'
_processor = None
_model = None
_device = None
_lock = Lock()

def get_model():
    global _processor, _model, _device
    with _lock:
        if _model is None:
            import torch
            from transformers import BlipProcessor, BlipForConditionalGeneration
            _device = 'cuda' if torch.cuda.is_available() else 'cpu'
            print('Loading BLIP model (first run downloads weights from Hugging Face)...', flush=True)
            _processor = BlipProcessor.from_pretrained(MODEL_ID)
            _model = BlipForConditionalGeneration.from_pretrained(MODEL_ID).to(_device)
            _model.eval()
            print('BLIP model ready on', _device, flush=True)
        return _processor, _model, _device

@app.get('/')
def home():
    return render_template('index.html')

@app.post('/caption')
def caption():
    upload = request.files.get('image')
    if not upload or not upload.filename:
        return jsonify(error='Please select an image.'), 400
    try:
        data = upload.read()
        image = ImageOps.exif_transpose(Image.open(BytesIO(data))).convert('RGB')
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
        return jsonify(error='Invalid image. Please choose JPG or PNG.'), 400
    try:
        import torch
        processor, model, device = get_model()
        inputs = processor(images=image, return_tensors='pt').to(device)
        with _lock, torch.inference_mode():
            ids = model.generate(**inputs, max_new_tokens=40)
        result = processor.decode(ids[0], skip_special_tokens=True).strip()
        return jsonify(caption=result or 'No caption generated.')
    except Exception:
        app.logger.exception('BLIP model failed')
        return jsonify(error='Model loading/generation failed. Check terminal, internet, and available RAM.'), 503

@app.errorhandler(413)
def too_large(error):
    return jsonify(error='Image must be smaller than 10 MB.'), 413

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=int(os.environ.get('PORT', '5000')), debug=False)
