import os
import cv2
import numpy as np
import joblib
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder

DATASET_PATH = "dataset"  # folder with disease images
IMG_SIZE = 128

X = []
y = []

for disease in os.listdir(DATASET_PATH):
    disease_path = os.path.join(DATASET_PATH, disease)
    if not os.path.isdir(disease_path):
        continue

    for img_name in os.listdir(disease_path):
        img_path = os.path.join(disease_path, img_name)
        img = cv2.imread(img_path)

        if img is None:
            continue

        img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
        X.append(img.flatten())
        y.append(disease)

X = np.array(X)
y = np.array(y)

label_encoder = LabelEncoder()
y_encoded = label_encoder.fit_transform(y)

model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X, y_encoded)

joblib.dump(model, "disease_model.pkl")
joblib.dump(label_encoder, "label_encoder.pkl")

print("✅ Model and Label Encoder saved successfully")