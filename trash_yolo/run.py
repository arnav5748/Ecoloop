from ultralytics import YOLO
import sys
import os

def main():
    if len(sys.argv) < 2:
        print("❌ Usage: python run.py <image_or_video_or_folder_path>")
        return

    source = sys.argv[1]

    if not os.path.exists(source) and not source.isdigit():
        print(f"❌ File/folder not found: {source}")
        return

    model = YOLO("best.pt")

    model.predict(
        source=source,
        conf=0.25,
        save=True
    )

    print("✅ Done! Check: runs/detect/predict/")

if __name__ == "__main__":
    main()
