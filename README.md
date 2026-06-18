# 🛡️ Phishing Website Detection Extension

A Machine Learning-powered Chrome Extension that detects potentially malicious phishing websites in real time.

The extension automatically analyzes the currently opened website and classifies it as:

* 🛡️ Safe
* 🚨 Phishing
* ⚠ Suspicious

using a trained Random Forest Machine Learning model.

---

## 🚀 Features

* Real-time website analysis
* Chrome Extension integration
* Machine Learning-based detection
* Automatic website scanning
* Risk level classification
* Confidence score display
* Timestamp tracking
* Flask backend API
* Random Forest classification model

---

## 📂 Project Structure

```text
Phishing-Website-Detection-Extension/
│
├── chrome_extension/
│   ├── manifest.json
│   ├── popup.html
│   └── popup.js
│
├── datasets/
│   ├── benign_list_big_final.csv
│   └── urldata.csv
│
├── models/
│   └── random_forest_model.pkl
│
├── app.py
├── train_model.py
├── requirements.txt
├── README.md
│
└── screenshots/
    ├── browser_demo.png
    ├── safe_website_detection.png
    └── phishing_detection.png
```

---

## 🧠 Machine Learning Model

### Algorithm

Random Forest Classifier

### Dataset Information

* Dataset Size: 10,000 URLs
* Total Features: 18
* Labels:

  * Legitimate Websites
  * Phishing Websites

### Training Results

```text
Loading dataset...
Dataset Shape: (10000, 18)

Training Random Forest Model...

Accuracy: 86.70%
```

### Model Performance

| Metric       | Value         |
| ------------ | ------------- |
| Algorithm    | Random Forest |
| Dataset Size | 10,000 URLs   |
| Features     | 18            |
| Accuracy     | 86.70%        |

---

## 🔍 Features Used

The model analyzes multiple URL characteristics including:

* IP Address Presence
* URL Length
* URL Depth
* Redirection Count
* HTTPS Usage
* TinyURL Detection
* Prefix/Suffix Detection
* DNS Record Availability
* Domain Age
* Web Traffic
* iFrame Usage
* Mouse Over Events
* Right Click Restrictions
* Website Forwarding

and other phishing-related indicators.

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/Phishing-Website-Detection-Extension.git
cd Phishing-Website-Detection-Extension
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Train Model

```bash
python train_model.py
```

### 4. Start Flask Server

```bash
python app.py
```

Server will run on:

```text
http://127.0.0.1:5000
```

---

## 🌐 Load Chrome Extension

1. Open Chrome
2. Go to:

```text
chrome://extensions/
```

3. Enable Developer Mode
4. Click Load Unpacked
5. Select:

```text
chrome_extension/
```

6. Pin the extension

---

## 📸 Screenshots

### Browser Extension Demo

![Browser Demo](screenshots/browser_demo.png)

### Safe Website Detection

![Safe Website Detection](screenshots/safe_website_detection.png)

### Phishing Website Detection

![Phishing Website Detection](screenshots/phishing_detection.png)

---

## 🖥️ How It Works

1. User opens a website.
2. Extension automatically extracts URL features.
3. Features are sent to Flask API.
4. Random Forest model predicts risk level.
5. Result is displayed inside the extension popup.

---

## 🛠️ Technologies Used

### Frontend

* HTML
* CSS
* JavaScript

### Backend

* Flask
* Python

### Machine Learning

* Scikit-Learn
* Random Forest Classifier
* Pandas
* NumPy

### Browser

* Chrome Extension Manifest V3

---

## 📈 Future Improvements

* Real confidence scores using predict_proba()
* WHOIS integration
* Domain reputation analysis
* VirusTotal API integration
* Blacklist database support
* Real-time URL monitoring
* Cloud deployment

---

## 👨‍💻 Author

Pranay M

Computer Science & Business Systems Student.

Interested in:

* Product Management
* Machine Learning
* AI Product Development


---

## 📄 License

This project is developed for educational and portfolio purposes.
