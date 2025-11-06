"""
Minimal Flask backend for document classification and automation simulation.
Run: python app.py
"""
import os
from flask import Flask, request, jsonify
import joblib
import traceback

MODEL_PATH = "model/model.pkl"

app = Flask(__name__)

def load_model():
    if not os.path.exists(MODEL_PATH):
        # If model missing, try to train using train_and_create_model.py
        try:
            import train_and_create_model
        except Exception as e:
            print("Could not train model automatically:", e)
    model = joblib.load(MODEL_PATH)
    return model

model = load_model()

def simulate_actions(label, text):
    # Simulate enterprise automation actions based on classification label.
    actions = []
    if label == "Finance":
        actions.append({"action": "Create AP ticket", "details": "Auto-create Accounts Payable ticket with invoice details."})
        actions.append({"action": "Notify finance@company.com", "details": "Send email to finance team for approval."})
    elif label == "HR":
        actions.append({"action": "Create HR case", "details": "Open HR case and assign to HR manager."})
        actions.append({"action": "Schedule onboarding", "details": "Create calendar invite for onboarding session."})
    elif label == "IT":
        actions.append({"action": "Create Incident", "details": "Open incident in ITSM and assign to on-call."})
        actions.append({"action": "Trigger automated remediation", "details": "Run predefined remediation playbook."})
    else:
        actions.append({"action": "Route to Manual Review", "details": "Route document to specialist queue."})
    return actions

@app.route("/health")
def health():
    return jsonify({"status":"ok"})

@app.route("/classify", methods=["POST"])
def classify():
    try:
        data = request.get_json(force=True)
        text = data.get("text","")
        if not text:
            return jsonify({"error":"no text provided"}), 400
        preds = model.predict_proba([text])
        labels = model.classes_
        best_idx = preds[0].argmax()
        label = labels[best_idx]
        confidence = float(preds[0][best_idx])
        actions = simulate_actions(label, text)
        return jsonify({"label": label, "confidence": confidence, "actions": actions})
    except Exception as e:
        traceback.print_exc()
        return jsonify({"error": str(e)}), 500
from flask import send_from_directory

@app.route("/")
def serve_frontend():
    return send_from_directory("../frontend", "index.html")

@app.route("/<path:path>")
def serve_static(path):
    return send_from_directory("../frontend", path)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
