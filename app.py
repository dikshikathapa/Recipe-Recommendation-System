# app.py

from flask import Flask, request, render_template, jsonify
from PIL import Image
import io
from predict import predict_image
from recommend import recommend_recipes

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("upload.html")
@app.route('/predict', methods=['POST'])
def predict():
    ...

    try:
        images = request.files.getlist("images[]")  # All uploaded images
        extra = request.form.get("extra", "")
        extra_list = [e.strip().lower() for e in extra.split(",") if e.strip()]

        detected = []

        # Process each image
        for img_file in images:
            if img_file.filename == "":
                continue

            img = Image.open(io.BytesIO(img_file.read())).convert("RGB")
            preds = predict_image(img)
            detected.extend(preds)

        # Remove duplicates + keep high confidence
        best = {}
        for item in detected:
            name = item["name"]
            conf = item["confidence"]
            if conf >= 0.6:
                if name not in best or conf > best[name]:
                    best[name] = conf

        detected_clean = [{"name": n, "confidence": c} for n, c in best.items()]

        # Add extra ingredients manually with confidence 1.0
        for e in extra_list:
            detected_clean.append({"name": e, "confidence": 1.0})

        # Get recipe recommendations
        result = recommend_recipes(
            detected_clean,
            extra_list=extra_list
        )

        return jsonify({
            "success": True,
            "detected": detected_clean,
            "perfect": result["perfect"],
            "good": result["good"],
        })

    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == "__main__":
    app.run(debug=True, port=5000)
