# scripts/msf_ai_cli.py

import argparse
from msf_ai.predict import predict_exploit

def main():
    parser = argparse.ArgumentParser(description="AI-Powered Metasploit Exploit Predictor")
    parser.add_argument("xml_path", help="Path to Nmap scan XML file")
    parser.add_argument("--model", default="msf_ai/model/exploit_predictor_model_rf.joblib", help="Path to trained model")
    args = parser.parse_args()

    prediction, proba = predict_exploit(args.xml_path, args.model)
    if prediction is None:
        print("❌ Could not extract features from scan.")
    else:
        print("\n🔐 Prediction Result:")
        print(f"→ Likely Outcome: **{prediction.upper()}**")
        print(f"→ Confidence: fail={proba[0]:.2f}, success={proba[1]:.2f}")

if __name__ == "__main__":
    main()

