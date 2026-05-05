import os
import sys
 # uses your existing logic
from src.predict import predict_audio


BASE_DIR = "data/raw"

def main():
    results = []

    for label_folder in os.listdir(BASE_DIR):
        folder_path = os.path.join(BASE_DIR, label_folder)
        if not os.path.isdir(folder_path):
            continue

        for file in os.listdir(folder_path):
            if file.endswith(".wav"):
                audio_path = os.path.join(folder_path, file)
                pred, conf = predict_audio(audio_path)

                results.append((audio_path, pred, conf))
                print(f"{audio_path} → {pred} ({conf:.2f})")

    print("\n=== DONE ===")
    print(f"Total files predicted: {len(results)}")

if __name__ == "__main__":
    main()
