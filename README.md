# 🎯 FocusSense

<div align="center">

**Real-time Iris-Based Attention Monitoring System**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![MediaPipe](https://img.shields.io/badge/MediaPipe-Latest-green.svg)](https://mediapipe.dev/)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

</div>

---

## 🧠 Overview

**FocusSense** is an advanced real-time attention monitoring system that leverages iris tracking and eyeball movement detection to measure user focus and engagement. Using computer vision and MediaPipe's face landmarker model, the system analyzes left/right eye movements through webcam input and provides instant feedback on attention deviations.

### ✨ Key Features

- **🎥 Real-Time Tracking** - Continuous iris and eye movement monitoring via webcam
- **⚡ Event-Based Detection** - Smart logic that triggers alerts based on movement events, not frames
- **🔔 Non-Blocking Alerts** - Smooth notifications that don't interrupt the monitoring process
- **📊 Performance Optimized** - Low latency processing for seamless user experience
- **🎯 Behavioral Analysis** - Accurate tracking of attention patterns and deviations

### 🎓 Use Cases

- **Interview Monitoring** - Track candidate attention during virtual interviews
- **Online Proctoring** - Monitor exam-takers for suspicious eye movements
- **Focus Analysis** - Measure concentration levels during tasks or learning sessions
- **Accessibility Tools** - Assist in attention training and behavioral research

---

## ⚙️ Installation

### Prerequisites

- Python 3.8 or higher
- Webcam (built-in or external)
- macOS, Linux, or Windows

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/Meghana0955/Focus-Sense.git
cd Focus-Sense
```

### 2️⃣ Create a Virtual Environment (Recommended)

**On macOS/Linux:**
```bash
python3 -m venv env
source env/bin/activate
```

**On Windows:**
```bash
python -m venv env
env\Scripts\activate
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Download MediaPipe Model

Download the Face Landmarker model and place it in the project root:

```bash
curl -O https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/latest/face_landmarker.task
```

**Alternative (if curl is not available):**
Download manually from [MediaPipe Models](https://storage.googleapis.com/mediapipe-models/face_landmarker/face_landmarker/float16/latest/face_landmarker.task) and place it in the project directory.

---

## ▶️ Running the Project

Start the FocusSense monitoring system:

```bash
python main.py
```

### Controls

| Key | Action |
|-----|--------|
| `ESC` | Exit the application |
| `Q` | Exit the application |

---

## 📁 Project Structure

```
Focus-Sense/
├── main.py                      # Main application entry point
├── models/face_landmarker.task         # MediaPipe face landmarker model
├── utils/alerts.py
├── config.py
├── requirements.txt             # Python dependencies
├── README.md                    # Project documentation
└── env/                         # Virtual environment (created during setup)
```

---

## 🔧 Configuration

The system uses predefined thresholds for attention detection. You can customize these parameters in `main.py`:

- **Movement Threshold** - Sensitivity for detecting eye movements
- **Alert Frequency** - Time between consecutive alerts
- **Detection Window** - Time frame for tracking movement patterns

---

## 🚀 Future Enhancements

We're continuously working to improve FocusSense. Upcoming features include:

- [ ] 📊 **Event Logging** - Export eye movement data to CSV for analysis
- [ ] ⏱️ **Attention Scoring** - Time-based metrics and attention score calculation
- [ ] 👁️ **Blink Detection** - Track blink rate and patterns
- [ ] 😴 **Drowsiness Detection** - Alert users when signs of fatigue are detected
- [ ] 🌐 **Cross-Platform Notifications** - Native alerts for Windows, macOS, and Linux
- [ ] 📱 **Web Dashboard** - Real-time analytics and historical attention data
- [ ] 🤖 **ML Classification** - Machine learning models for advanced attention prediction
- [ ] 🎨 **Customizable UI** - User-friendly interface with adjustable settings
- [ ] 📈 **Performance Reports** - Generate detailed focus and attention reports

---

## 🛠️ Dependencies

Core libraries used in this project:

- **OpenCV** - Video capture and image processing
- **MediaPipe** - Face landmark detection and iris tracking
- **NumPy** - Numerical computations
- **Python 3.8+** - Programming language

For a complete list, see `requirements.txt`.

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. Fork the repository
2. Create a feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 👥 Authors

- **Meghana** - *Initial work* - [@Meghana0955](https://github.com/Meghana0955)

---

## 🙏 Acknowledgments

- Google MediaPipe team for the excellent face landmarker model
- OpenCV community for computer vision tools
- Contributors and testers who helped improve FocusSense

---

## 📞 Support

If you encounter any issues or have questions:

- 🐛 Open an [Issue](https://github.com/Meghana0955/Focus-Sense/issues)
- 💬 Start a [Discussion](https://github.com/Meghana0955/Focus-Sense/discussions)
- ⭐ Star the repo if you find it useful!

---

<div align="center">

**Made with ❤️ for better focus and attention tracking**

</div>
