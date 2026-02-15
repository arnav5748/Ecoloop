from ultralytics import YOLO
import tkinter as tk
from tkinter import filedialog, messagebox
import os
import glob

def pick_and_detect():
    file_path = filedialog.askopenfilename(
        title="Select an image",
        filetypes=[("Images", "*.jpg *.jpeg *.png *.webp *.bmp")]
    )

    if not file_path:
        return

    try:
        model = YOLO("best.pt")

        results = model.predict(source=file_path, conf=0.25, save=True)

        # YOLO saves into something like runs/detect/predict, predict2, ...
        save_dir = results[0].save_dir  # path to predict folder
        out_path = os.path.join(save_dir, os.path.basename(file_path))

        # If output extension differs (rare), fallback search
        if not os.path.exists(out_path):
            candidates = glob.glob(os.path.join(save_dir, "*"))
            out_path = candidates[0] if candidates else None

        if out_path and os.path.exists(out_path):
            os.startfile(out_path)  # opens image on Windows
            messagebox.showinfo("✅ Done", f"Opened result:\n{out_path}")
        else:
            messagebox.showinfo("✅ Done", f"Saved in:\n{save_dir}")

    except Exception as e:
        messagebox.showerror("Error", str(e))

root = tk.Tk()
root.title("Trash Detector (YOLOv8)")
root.geometry("380x180")

title = tk.Label(root, text="Trash Detector", font=("Arial", 16, "bold"))
title.pack(pady=10)

btn = tk.Button(root, text="Select Image + Detect", command=pick_and_detect, font=("Arial", 12))
btn.pack(pady=20)

note = tk.Label(root, text="Model: best.pt", font=("Arial", 10))
note.pack()

root.mainloop()
