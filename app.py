from flask import Flask, request, render_template
from werkzeug.utils import secure_filename
import requests
import os
from extractor import (
    extract_tables_from_pdf,
    extract_tables_from_excel,
    extract_tables_from_word,
    extract_tables_from_txt,
)

app = Flask(__name__)

# Replace with your actual OpenWeatherMap API key
OWM_API_KEY = "your_openweathermap_api_key_here"

app.config['UPLOAD_FOLDER'] = 'uploads'
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)


@app.route('/')
def home():
    cities = ["New York", "London", "Tokyo", "Sydney", "Cairo", "São Paulo", "Johannesburg"]
    weather_data = []

    for city in cities:
        try:
            url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={OWM_API_KEY}&units=metric"
            resp = requests.get(url)
            data = resp.json()
            if resp.status_code == 200:
                weather = {
                    "city": city,
                    "temperature": data["main"]["temp"],
                    "description": data["weather"][0]["description"].capitalize(),
                    "humidity": data["main"]["humidity"],
                    "wind_speed": data["wind"]["speed"],
                }
                weather_data.append(weather)
            else:
                weather_data.append({
                    "city": city,
                    "temperature": "-",
                    "description": "Not available",
                    "humidity": "-",
                    "wind_speed": "-"
                })
        except Exception:
            weather_data.append({
                "city": city,
                "temperature": "-",
                "description": "Error",
                "humidity": "-",
                "wind_speed": "-"
            })

    return render_template('home.html', weather_data=weather_data)


@app.route('/upload', methods=['GET', 'POST'])
def upload_file():
    data = None
    if request.method == "POST":
        file = request.files.get("file")
        if file:
            filename = secure_filename(file.filename)
            filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)

            file.save(filepath)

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
                    data = {"error": "Unsupported file type"}
            except Exception as e:
                data = {"error": str(e)}

    return render_template('upload.html', data=data)


if __name__ == "__main__":
    app.run(debug=True)
