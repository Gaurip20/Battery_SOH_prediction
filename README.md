# 🔋 Battery State of Health (SOH) Prediction

## 📌 Project Overview

This project predicts the **State of Health (SOH)** of a battery using a **deep learning LSTM model**.
SOH indicates the remaining capacity of a battery compared to its original condition.

👉 It helps in:

* Battery monitoring
* Predictive maintenance
* Electric vehicle performance analysis

---

## ⚙️ Technologies Used

* Python
* Streamlit (for web app)
* TensorFlow / Keras (LSTM model)
* NumPy, Pandas
* Scikit-learn (scaling)

---

## 🧠 Model Description

The model is based on **LSTM (Long Short-Term Memory)**, which is suitable for time-series data.

### Input Features:

* Cycle
* Voltage
* Current
* Temperature
* Capacity

### Output:

* SOH (State of Health)

---

## 🚀 How to Run Locally

### 1️⃣ Install dependencies

```bash
pip install -r requirements.txt
```

### 2️⃣ Run the app

```bash
streamlit run app.py
```

### 3️⃣ Open in browser

```
http://localhost:8501
```

---

## 🌐 Deployment

This app can be deployed using:

* Streamlit Cloud
* GitHub integration

---

## 📂 Project Structure

```
project-folder/
│── app.py
│── requirements.txt
│── soh_lstm_model.h5
│── scaler_X.pkl
│── scaler_y.pkl
```

---

## 📊 Features

* User input interface
* Real-time SOH prediction
* Scaled input processing
* LSTM-based prediction

---

## 🎯 Future Improvements

* Add graphs & visualization
* Real-time battery data integration
* Mobile app version
* Improve model accuracy

---

## 👩‍💻 Author

GAURI PAWAR

---

## 📌 Conclusion

This project demonstrates how **deep learning can be used for battery health prediction**, enabling smarter energy management and longer battery life.
