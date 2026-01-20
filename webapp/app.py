from flask import Flask, render_template, request, redirect
import os
from msf_ai.predict import parse_nmap_xml, predict_exploit
import traceback

app = Flask(__name__)
UPLOAD_FOLDER = os.path.join(os.path.dirname(__file__), 'uploads')
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route("/", methods=["GET", "POST"])
def index():
    prediction_result = None
    confidence = None
    features = {}
    modules = []
    error = None

    if request.method == "POST":
        try:
            file = request.files["file"]
            if file.filename.endswith(".xml"):
                filepath = os.path.join(UPLOAD_FOLDER, file.filename)
                file.save(filepath)

                features = parse_nmap_xml(filepath)
                prediction_result, confidence = predict_exploit(filepath, "msf_ai/model/exploit_predictor_model_rf.joblib")

                # Example module recommendation logic
                if features:
                    modules = [
                        f"exploit/{features['protocol']}/service_dummy_1",
                        f"exploit/{features['protocol']}/service_dummy_2"
                    ]

            else:
                error = "Invalid file type. Please upload an .xml file."
        except Exception as e:
            error = str(e) + "\n" + traceback.format_exc()

    return render_template("index.html", prediction_result=prediction_result, confidence=confidence, features=features, modules=modules, error=error)

if __name__ == "__main__":
    app.run(debug=True)
