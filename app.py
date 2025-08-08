# app.py

from flask import Flask, render_template ,send_from_directory
from tools.excel_to_pdf import excel_to_pdf_bp
from tools.pdf_to_excel import pdf_to_excel_bp
from tools.pdf_to_ppt import pdf_to_ppt_bp
from tools.wod_to_pdf import word_to_pdf_bp  # Adjust path
from tools.ppt_to_pdf import ppt_to_pdf_bp  # Adjust path
from flask_cors import CORS
import os
from tools.pdf_to_word import pdf_to_word_bp
# from tools.pdf_to_word import pdf_to_word_bp


app = Flask(__name__)
app.config['UPLOAD_FOLDER'] = 'uploads' 
app.config['OUTPUT_FOLDER'] = 'outputs'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024

# Ensure folders exist
import os
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)
os.makedirs(app.config['OUTPUT_FOLDER'], exist_ok=True)

# Register Blueprint
# app.register_blueprint(pdf_to_word_bp, url_prefix='/tools')
app.register_blueprint(pdf_to_word_bp ,url_prefix='/tools')
app.register_blueprint(excel_to_pdf_bp, url_prefix='/tools')
app.register_blueprint(pdf_to_excel_bp, url_prefix='/tools' )
app.register_blueprint(word_to_pdf_bp, url_prefix='/tools')
app.register_blueprint(ppt_to_pdf_bp, url_prefix='/tools')
app.register_blueprint(pdf_to_ppt_bp, url_prefix='/tools')
# app.register_blueprint(pdf_to_word_bp, url_prefix='/tools' )

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/compress-pdf')
def compress_pdf():
    return send_from_directory('static', 'compress-pdf.html')

@app.route('/img-to-pdf')
def img_to_pdf():
    return send_from_directory('static', 'img-to-pdf.html')

@app.route('/jpg-to-pdf')
def jpg_to_pdf():
    return send_from_directory('static', 'jpg-to-pdf.html')

@app.route('/merge-pdf')
def merge_pdf():
    return send_from_directory('static', 'merge-pdf.html')

@app.route('/pdf-to-img')
def pdf_to_img():
    return send_from_directory('static', 'pdf-to-img.html')

@app.route('/pdf-watermark')
def pdf_watermark():
    return send_from_directory('static', 'pdf-watermark.html')

@app.route('/split-pdf')
def split_pdf():
    return send_from_directory('static', 'suplit-pdf.html')  # Agar file ka naam 'suplit-pdf.html' hai





if __name__ == '__main__':
    import os
    port = int(os.environ.get("PORT", 8000))
    app.run(debug=True, host='0.0.0.0', port=port)
