from flask import Flask, request, render_template
from werkzeug.utils import secure_filename
import os
from extractor import (
    extract_tables_from_pdf,
    extract_tables_from_excel,
    extract_tables_from_word,
    extract_tables_from_txt,
)

app = Flask(__name__)

# Directory to temporarily save uploaded files
app.config['UPLOAD_FOLDER'] = 'uploads'

# Create the uploads directory if it does not exist to avoid errors
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def upload_file():
    """
    Handle file upload and table extraction from supported file formats.
    On GET: render upload form.
    On POST: save file, extract tables, and render results as JSON.
    """
    data = None
    if request.method == "POST":
        file = request.files.get("file")
        if file:
            # Sanitize filename to prevent security issues
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)

            # Save uploaded file to disk
            file.save(filepath)

            # Detect file extension to choose extraction method
            ext = filename.rsplit('.', 1)[1].lower()
            try:
                if ext == 'pdf':
                    data = extract_tables_from_pdf(filepath)
                elif ext in ['xls', 'xlsx']:
                    data = extract_tables_from_excel(filepath)
                elif ext == 'docx':
                    data = extract_tables_from_word(filepath)
                elif ext in ['txt', 'csv']:
                    data = extract_tables_from_txt(filepath)
                else:
                    # Unsupported file type
                    data = {"error": "Unsupported file type"}
            except Exception as e:
                # Catch and display extraction errors (e.g. corrupted file or no tables found)
                data = {"error": str(e)}

    # Render the upload page with or without extracted data
    return render_template("upload.html", data=data)

if __name__ == "__main__":
    # Run the Flask app in debug mode for development
    app.run(debug=True)
