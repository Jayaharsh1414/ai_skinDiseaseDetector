# app.py
from flask import Flask, render_template, request
from predict import predict

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():
    result = None
    if request.method == 'POST':
        img = request.files['image']
        img_path = f'uploads/{img.filename}'
        img.save(img_path)
        pred, conf = predict(img_path)
        result = f'Diagnosis: {pred}, Confidence: {conf:.2f}'
    return render_template('index.html', result=result)

if __name__ == '__main__':
    app.run(debug=True)
