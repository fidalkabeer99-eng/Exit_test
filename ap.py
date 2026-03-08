from flask import Flask, request, render_template
import joblib
import numpy as np

app = Flask(__name__)

model = joblib.load("model.pkl")

@app.route('/')
def home():
    return render_template('ind.html')

@app.route('/predict', methods=['POST'])
def predict():

    song_english = request.form['song_english']
    group_solo = request.form['group_solo']
    danceability = float(request.form['danceability'])
    energy = float(request.form['energy'])

    # Encoding
    song_english = 1 if song_english == "Yes" else 0
    group_solo = 1 if group_solo == "Solo" else 0

    input_data = np.array([[song_english, group_solo, danceability, energy]])

    prediction = model.predict(input_data)[0]

    return render_template('ind.html', prediction_text=f"Predicted Points: {prediction}")

if __name__ == "__main__":
    app.run(debug=True)