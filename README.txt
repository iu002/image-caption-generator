IMAGE CAPTION GENERATOR - BLIP EDITION

No model.h5 or tokenizer.pkl required. Uses pretrained Salesforce/blip-image-captioning-base.
The actual pretrained model weights are NOT inside this ZIP: Hugging Face downloads them
on first caption request, then caches them on your computer. Internet required first time.
Requires sufficient disk space and memory. Captions are generated locally after download.

WINDOWS RUN STEPS
1. Install Python 3.10 or 3.11 (64-bit), check "Add Python to PATH".
2. Extract ZIP, open BLIP_Image_Caption_Generator folder.
3. Double-click start.bat. It creates .venv, installs packages and runs Flask.
4. Keep command window open. In browser open http://127.0.0.1:5000/
5. Choose JPG/PNG, click Generate Caption.
6. First request downloads the BLIP model. Later requests use cached model.

MANUAL (VS Code terminal, inside project folder):
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe app.py

DO NOT double-click templates/index.html. Always use the localhost URL.
If download or installation fails, copy the exact terminal error for diagnosis.
Model source: https://huggingface.co/Salesforce/blip-image-captioning-base
