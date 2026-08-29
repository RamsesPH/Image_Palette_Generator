# Image Palette Generator

A Flask-based color extraction tool that analyzes uploaded images and generates a downloadable color palette.  
It uses KMeans clustering to identify dominant colors and provides both HEX and RGB values.  
The UI supports drag‑and‑drop uploads via Flask‑Dropzone and displays the extracted palette with copy‑to‑clipboard functionality.

---

## How It Works

1. User uploads an image using Dropzone.
2. The image is resized and saved to `/static/images/`.
3. KMeans clustering extracts the dominant colors.
4. Colors are converted to HEX and RGB.
5. The palette is rendered in the UI.
6. User can download the palette as a PNG.

---

## Core Modules

### `image_processing.py`
- Handles KMeans clustering  
- Converts RGB → HEX  
- Returns palette + hex list  

### `file_utils.py`
- Validates file extensions  
- Resizes and saves uploaded images  

### `palette_export.py`
- Generates a PNG palette using Pillow  
- Draws swatches + labels  

### `routes.py`
- Upload route  
- Result route  
- Download palette route  

---

## Project Structure

├── README.md
├── app
│   ├── __init__.py
│   ├── __pycache__
│   │   ├── __init__.cpython-311.pyc
│   │   └── routes.cpython-311.pyc
│   ├── routes.py
│   ├── services
│   │   ├── __pycache__
│   │   │   ├── file_utils.cpython-311.pyc
│   │   │   ├── image_processing.cpython-311.pyc
│   │   │   └── palette_export.cpython-311.pyc
│   │   ├── file_utils.py
│   │   ├── image_processing.py
│   │   └── palette_export.py
│   ├── static
│   │   ├── css
│   │   │   └── styles.css
│   │   └── images
│   │       
│   └── templates
│       ├── base.html
│       ├── index.html
│       └── result2.html
├── requirements.txt
├── run.py
└── venv
  

---

## Installation

git clone https://github.com/YOUR_USERNAME/image-palette-generator.git (github.com in Bing)
cd image-palette-generator
pip install -r requirements.txt


---

## Future Enhancements

- Sort colors by brightness  
- Export palette as CSS variables  
- Export palette as JSON  
- Add HSL labels  
- Add palette history  
- Add theme generator (light/dark mode from palette)  

---

## License

MIT License
