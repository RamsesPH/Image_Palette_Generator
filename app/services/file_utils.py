import os
from werkzeug.utils import secure_filename
from PIL import Image

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

def save_resized_image(file, upload_folder):
    filename = secure_filename(file.filename)
    file_path = os.path.join(upload_folder, filename)

    img = Image.open(file)
    width, height = img.size

    if width > height:
        new_width = 600
        new_height = int(height * (new_width / width))
    else:
        new_height = 400
        new_width = int(width * (new_height / height))

    resized_img = img.resize((new_width, new_height), Image.LANCZOS)
    resized_img.save(file_path)

    return file_path
