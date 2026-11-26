VisionWell – AI-Based Workstation Wellness Monitoring System

1. Project Title and Overview

VisionWell is an AI-based workstation wellness monitoring system designed to help users maintain a comfortable and balanced working environment.

The system uses IoT sensors connected to an ESP32-S3 to monitor environmental conditions and viewing distance. The collected sensor readings are processed by a machine learning model to classify environmental wellness risk into three categories: Low Risk, Moderate Risk, and High Risk.

A locally hosted Streamlit dashboard displays sensor readings, predictions, alerts, analytics, and personalized recommendations.

VisionWell aims to encourage better workstation habits through real-time environmental monitoring without using cameras or wearable devices.

2. Problem Statement

People spend considerable time working on laptops and computers, often in environments that may not provide comfortable viewing distances, lighting, temperature, or humidity conditions.

Without continuous monitoring, users may overlook these environmental factors and develop uncomfortable workstation habits.

Traditional monitoring approaches may require wearable devices, cameras, or cloud-based systems.

Therefore, there is a need for a simple, camera-free and locally operated system that monitors workstation conditions and provides useful feedback to users.

3. Proposed Solution

VisionWell proposes an IoT-based workstation wellness monitoring system integrated with machine learning.

The ESP32-S3 collects data from connected sensors, including:

- VL53L0X: Measures the distance between the user and the workstation.
- BH1750: Measures ambient light intensity in lux.
- DHT11: Measures temperature and relative humidity.

(Static predefined CO₂ data is used for supplementary environmental analysis instead of a physical CO₂ sensor.)

The sensor readings are transmitted to a local Python application through serial communication.

A machine learning-based Decision Tree classifier analyses the input features and predicts a wellness risk category.

The results are presented through a Streamlit dashboard, which provides real-time monitoring, visualizations, alerts, and recommendations.

The system is designed to operate locally without depending on cloud services.

4. Key Features

- Real-time workstation distance monitoring.
- Ambient light intensity measurement.
- Temperature and humidity monitoring.
- Machine learning-based risk classification.
- Three risk categories: Low Risk, Moderate Risk, and High Risk.
- Live sensor monitoring through a Streamlit dashboard.
- In-app alerts and desktop notifications.
- Personalized environmental recommendations.
- Historical sensor data and analytics.
- Session and workstation presence tracking.
- What-if prediction functionality.
- Local data processing without cloud dependency.
- Camera-free and non-wearable monitoring approach.

5. Technologies Used

 Hardware
- ESP32-S3 Development Board
- VL53L0X Time-of-Flight Distance Sensor
- BH1750 Ambient Light Sensor
- DHT11 Temperature and Humidity Sensor

 Software and Programming
- Python
- C++ (Arduino Framework)
- Streamlit
- Pandas
- NumPy
- Scikit-learn
- Joblib
- SQLite
- Flask
- PySerial

 Machine Learning
- Decision Tree Classifier
- Data preprocessing
- Model training and evaluation
- Risk classification

 Development Tools
- Visual Studio Code
- Arduino IDE
- Git
- GitHub

6. Installation and Setup Instructions

 Prerequisites

Install the following software:

- Python 3.x
- Visual Studio Code
- Arduino IDE
- Git

 Step 1: Clone the Repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
```

Navigate to the project directory:

```bash
cd VisionWell_Dashboard
```

 Step 2: Create a Virtual Environment

```bash
python -m venv .venv
```

Activate the environment on Windows:

```powershell
.venv\Scripts\activate
```

 Step 3: Install Dependencies

If a `requirements.txt` file is available:

```bash
pip install -r requirements.txt
```

Step 4: Configure the ESP32-S3

1. Open the ESP32 sensor firmware in Arduino IDE.
2. Install the required sensor libraries.
3. Select the appropriate ESP32-S3 board.
4. Configure the correct COM port.
5. Upload the firmware to the ESP32-S3.

 Step 5: Connect the Sensors

| Sensor | ESP32-S3 Pin |
|---|---|
| VL53L0X SDA | GPIO 5 |
| VL53L0X SCL | GPIO 6 |
| VL53L0X XSHUT | GPIO 4 |
| BH1750 SDA | GPIO 11 |
| BH1750 SCL | GPIO 10 |
| DHT11 DATA | GPIO 7 |

Connect the sensor power and ground pins appropriately, ensuring a common ground.

 7. How to Run the Project

After completing the installation and hardware configuration:

Terminal 1 – Start the local sensor receiver

```bash
python sensor_receiver.py
```

Terminal 2 – Start the ESP32 serial reader

```bash
python esp32_serial_reader.py
```

Terminal 3 – Launch the Streamlit dashboard

```bash
streamlit run app.py
```

Open the local URL displayed in the terminal, usually:

```text
http://localhost:8501
```

Once the hardware and software components are running, the dashboard can display the received sensor readings and available predictions.

8. Project Architecture and Workflow

The VisionWell system follows a modular architecture consisting of hardware sensing, data communication, machine learning, and dashboard visualization.

Workflow

1. Sensor Data Collection: The ESP32-S3 collects distance, ambient light, temperature, and humidity readings.
2. Serial Communication: Sensor readings are transmitted from the ESP32-S3 to the local computer.
3. Data Reception: A Python serial reader receives and forwards the sensor data to the local receiver.
4. Data Processing: The backend validates and processes the received sensor readings.
5. Machine Learning Prediction: The Decision Tree model classifies the workstation conditions into risk categories.
6. Dashboard Visualization: Streamlit displays sensor values, predictions, alerts, analytics, and recommendations.

 Architecture

```text
       ESP32-S3
           |
     IoT Sensors
           |
   Serial Communication
           |
  Python Serial Reader
           |
   Local Sensor Receiver
           |
    Data Processing
           |
   Decision Tree Model
           |
   Streamlit Dashboard
           |
 Predictions | Alerts
 Analytics   | Recommendations
```

9. Team Members and Contributions

| Team Member | Contribution |

| Rithanya | Machine Learning model training, evaluation, and integration |
| Priyadharshini | Hardware development and sensor connections |
| Lakshitha | Dashboard and frontend development |
| Sabariananthan | Backend development, integration, and testing |

 Future Enhancements

- Integration of a dedicated CO₂ sensor for indoor air-quality monitoring.
- Improved machine learning performance using real-world sensor datasets.
- Enhanced personalized recommendations.
- Additional environmental monitoring capabilities.
- Further improvements to prediction accuracy and system reliability.

 Project Objective

VisionWell aims to create a practical, intelligent, and accessible workstation wellness monitoring solution by combining IoT sensors, machine learning, and a locally hosted dashboard.
