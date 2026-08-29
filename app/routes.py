from flask import Blueprint, render_template, request, session, redirect, url_for, current_app
from app.services.file_utils import allowed_file, save_resized_image
from app.services.image_processing import process_image
from flask import send_file
from app.services.palette_export import generate_palette_png

bp = Blueprint('routes', __name__)

@bp.route('/', methods=['GET'])
def index():
    return render_template('index.html')

@bp.route('/upload', methods=['POST'])
def upload():
    file = request.files.get('file')

    if file and allowed_file(file.filename):
        upload_folder = current_app.config['UPLOAD_FOLDER_PATH']
        file_path = save_resized_image(file, upload_folder)

        color_palette, hex_codes = process_image(file_path)

        session['output_path'] = file_path
        session['color_palette'] = color_palette
        session['hex_codes'] = hex_codes
        
        print("UPLOAD ROUTE TRIGGERED")
        print("HEX CODES:", hex_codes)

        return redirect(url_for('routes.result'))
        #return "Upload Success"

    return redirect(url_for('routes.index'))
    #return "Upload Failed", 400

@bp.route('/result', methods=['GET'])
def result():
    file_path = session.get('output_path')
    color_palette = session.get('color_palette')
    hex_codes = session.get('hex_codes')

    print("RESULT ROUTE CALLED")
    print("FILE PATH:", file_path)
    print("HEX CODES:", hex_codes)
    print("COLOR PALETTE:", color_palette)
    
    return render_template('result2.html',
                           file_path=file_path,
                           hex_codes=hex_codes,
                           color_palette=color_palette,
                           )

@bp.route('/download_palette')
def download_palette():
    hex_codes = session.get('hex_codes')

    if not hex_codes:
        return "No palette available", 400

    img_bytes = generate_palette_png(hex_codes)

    return send_file(
        img_bytes,
        mimetype='image/png',
        as_attachment=True,
        download_name='palette.png'
    )