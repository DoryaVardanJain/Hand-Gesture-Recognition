# ✋ Hand Gesture Recognition using OpenCV (macOS Optimized)

A real-time **Hand Gesture Recognition System** built using **Python** and **OpenCV**.
This project detects hand gestures like **Fist ✊, Peace ✌️, Open Hand ✋**, and counts **1–5 fingers** using computer vision techniques (no AI/ML).

---

## 🚀 Features

* 🎥 Real-time webcam detection
* ✊ Detects **Fist gesture**
* ✌️ Detects **Peace (Swag) gesture**
* ✋ Detects **Open hand**
* 🔢 Counts **1 to 5 fingers**
* ⚡ Optimized for **macOS (AVFoundation backend)**
* 🧠 Uses **contours, convex hull, and convexity defects**

---

## 🛠️ Tech Stack

* Python
* OpenCV
* NumPy

---

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/your-username/hand-gesture-recognition.git
cd hand-gesture-recognition
```

### 2. Install dependencies

```bash
pip install opencv-python numpy
```

---

## ▶️ How to Run

```bash
python3 hand.py
```

---

## ⚙️ How It Works

1. Captures video from webcam
2. Defines a **Region of Interest (ROI)**
3. Applies **HSV skin detection**
4. Removes noise using filters
5. Detects **hand contour**
6. Uses:

   * Convex Hull
   * Convexity Defects
7. Calculates:

   * Finger count
   * Gesture classification

---

## 🎯 Supported Gestures

| Gesture          | Output        |
| ---------------- | ------------- |
| ✊ Fist           | `FIST ✊`      |
| ☝️ One Finger    | `1 Finger`    |
| ✌️ Peace         | `PEACE ✌️`    |
| 🤟 Three Fingers | `3 Fingers`   |
| 🖖 Four Fingers  | `4 Fingers`   |
| ✋ Open Hand      | `OPEN HAND ✋` |

---

## ⚡ Important Usage Tips

* Keep your hand inside the **green box (ROI)**
* Use **good lighting** for better accuracy
* Avoid complex or skin-colored backgrounds
* Spread fingers clearly for correct detection

---

## ⚠️ Limitations

* Accuracy depends on lighting conditions
* May misclassify gestures if fingers are too close
* Not as accurate as AI-based models

---

## 🚀 Future Improvements

* 👍 Thumbs up / thumbs down detection
* 🎮 Gesture-based controls (volume, mouse, etc.)
* 🤖 Integration with AI models for higher accuracy
* 📱 Cross-platform optimization

---

## 🤝 Contributing

Feel free to fork this repo and improve it!
Pull requests are welcome 🚀

---

## 📄 License

This project is open-source and available under the MIT License.

---

## 👨‍💻 Author

**Dorya Vardan Jain**

---

## ⭐ Show Your Support

If you like this project, give it a ⭐ on GitHub!
