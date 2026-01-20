# msf_ai/predict.py

import xml.etree.ElementTree as ET
import pandas as pd
import joblib
from sklearn.preprocessing import LabelEncoder

def parse_nmap_xml(xml_file):
    tree = ET.parse(xml_file)
    root = tree.getroot()

    for host in root.findall('host'):
        ports_info = host.find('ports')
        if ports_info is None:
            continue
        for port in ports_info.findall('port'):
            port_id = port.attrib['portid']
            protocol = port.attrib['protocol']
            state = port.find('state').attrib['state']
            if state == 'open':
                return {
                    "port": port_id,
                    "protocol": protocol,
                    "os": "unknown",
                    "service": "unknown",
                    "version": "unknown"
                }
    return None

def load_label_encoders():
    encoders = {}
    port_le = LabelEncoder()
    protocol_le = LabelEncoder()
    os_le = LabelEncoder()
    service_le = LabelEncoder()
    version_le = LabelEncoder()

    port_le.fit([str(p) for p in range(0, 65536)] + ['unknown'])
    protocol_le.fit(['tcp', 'udp', 'unknown', '6', '17'])
    os_le.fit(['unknown'])
    service_le.fit(['unknown'])
    version_le.fit(['unknown'])

    encoders['port'] = port_le
    encoders['protocol'] = protocol_le
    encoders['os'] = os_le
    encoders['service'] = service_le
    encoders['version'] = version_le
    return encoders

def preprocess_input(sample_dict, encoders, model):
    df = pd.DataFrame([sample_dict])
    df = df.astype(str)
    for col in df.columns:
        if col in encoders:
            df[col] = encoders[col].transform(df[col])
    df = df.reindex(columns=model.feature_names_in_)
    return df

def predict_exploit(xml_file, model_path):
    parsed = parse_nmap_xml(xml_file)
    if not parsed:
        return None, None

    model = joblib.load(model_path)
    encoders = load_label_encoders()
    input_vector = preprocess_input(parsed, encoders, model)
    prediction = model.predict(input_vector)[0]
    proba = model.predict_proba(input_vector)[0]
    return prediction, proba

def predict_from_nmap(xml_path):
    # (same parsing logic as CLI)
    import joblib
    import pandas as pd
    from msf_ai.msf_ai_cli import parse_nmap_xml, build_feature_vector, FEATURE_COLUMNS
    from sklearn.preprocessing import LabelEncoder

    # Load model
    model = joblib.load("msf_ai/model/exploit_predictor_model_rf.joblib")

    # Extract features
    features = parse_nmap_xml(xml_path)
    input_vector = build_feature_vector(features)
    input_vector = pd.DataFrame([input_vector], columns=FEATURE_COLUMNS)

    # Encode
    le = LabelEncoder()
    for col in input_vector.columns:
        input_vector[col] = le.fit_transform(input_vector[col].astype(str))

    prediction = model.predict(input_vector)[0]
    probs = model.predict_proba(input_vector)[0]
    return prediction.upper(), probs

