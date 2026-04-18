# Eye Blink Detection System for Assistive Communication

## 📋 Overview

This is a Django-based web application that integrates eye blink detection technology to provide an assistive communication system for individuals with limited mobility. The system uses computer vision to detect eye blinks and translates them into selectable menu options for communication, emergency alerts, and service requests.

## ✨ Features

### Web Application
- **User Authentication**: Registration and login system for healthcare providers and caregivers
- **Patient Management**: Add, view, and manage patients with their emergency contact information
- **Activity Logging**: Track all eye blink detection sessions and user activities
- **Admin Dashboard**: Administrative panel to manage users and view all system activities
- **User Blocking**: Admin can block/unblock user accounts

### Eye Blink Detection System
- **Real-time Detection**: Uses computer vision (OpenCV + dlib) to detect eye blinks in real-time
- **Menu Navigation**: Navigate through menus using long blinks (4+ seconds) and short blinks
- **Communication Options**:
  - **Emergency Menu**: Medical Assistance, Emergency Help, Fire Emergency, Intruder Alert
  - **Pre-built Messages**: Common phrases (Yes, No, greetings, questions, etc.)
  - **Food/Drink Menu**: Request Porridge, Water, Milk, Tea, Coffee, Juice, etc.
- **Text-to-Speech**: Selected options are spoken aloud using pyttsx3
- **Email Notifications**: Emergency messages can be sent via email gateway
- **Visual Interface**: Display menu options with images for visual feedback

## 🛠️ Technology Stack

### Backend
- **Django 3.2.7**: Python web framework
- **SQLite**: Database (default)

### Computer Vision & AI
- **OpenCV**: Image processing and video capture
- **dlib**: Facial landmark detection
- **imutils**: Image processing utilities
- **SciPy**: Distance calculations for eye aspect ratio

### Additional Features
- **pyttsx3**: Text-to-speech conversion
- **pycurl**: HTTP requests for email notifications
- **playsound**: Audio playback

## 📦 Installation

### Prerequisites
- Python 3.8 or higher
- pip (Python package manager)
- Webcam for eye blink detection

### Step 1: Clone the Repository

```bash
git clone https://github.com/mrjoelm10/Prasanth.git
cd Prasanth
```

### Step 2: Create Virtual Environment

```bash
# Windows
python -m venv myenv
myenv\Scripts\activate

# Linux/Mac
python3 -m venv myenv
source myenv/bin/activate
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

**Note**: The `dlib` library requires CMake to be installed on your system:
- **Windows**: Download from https://cmake.org/download/
- **Ubuntu/Debian**: `sudo apt-get install cmake`
- **Mac**: `brew install cmake`

### Step 4: Download Facial Landmark Predictor

The eye blink detection requires the dlib facial landmark predictor file:

```bash
# Download the shape predictor file
wget http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2
bzip2 -d shape_predictor_68_face_landmarks.dat.bz2
```

Place the `shape_predictor_68_face_landmarks.dat` file in the `eye_blink_det/` directory.

### Step 5: Database Setup

```bash
# Run migrations
python manage.py makemigrations
python manage.py migrate

# Create superuser (admin account)
python manage.py createsuperuser
```

### Step 6: Run the Application

```bash
# Start Django development server
python manage.py runserver
```

The web application will be available at: `http://localhost:8000`

## 🚀 Usage

### Web Application

1. **Access the Application**: Open your browser and navigate to `http://localhost:8000`

2. **Register an Account**: 
   - Click on "Register"
   - Fill in your details (name, email, phone, password)
   - Submit the form

3. **Login**:
   - Use your registered email and password
   - **Admin Login**: email: `admin@gmail.com`, password: `admin`

4. **Add a Patient**:
   - Navigate to "Add Patient"
   - Enter patient details (name, age, gender, emergency contact)
   - Save the patient information

5. **Start Eye Blink Detection**:
   - Go to "View Patients"
   - Select a patient and click "Start Eye Blink Detection"
   - The eye blink detection application will launch

### Eye Blink Detection Controls

The system uses two types of blinks:
- **Long Blink (4+ seconds)**: Enter/confirm selection
- **Short Blink**: Navigate through menu options

#### Menu Navigation Flow:

1. **Main Menu** (Long blink to enter):
   - Option 1: Emergency Menu
   - Option 2: Pre-built Messages
   - Option 3: Food Menu

2. **Using the Menus**:
   - Short blinks cycle through options
   - Long blink (4 seconds) selects the highlighted option
   - Selected option is announced via text-to-speech
   - Emergency messages are sent via email

3. **Exit**: Press `q` key to quit the eye blink detection window

## 📁 Project Structure

```
eyeblink_detection/
├── eyeblink_detection/          # Django project settings
│   ├── settings.py              # Project configuration
│   ├── urls.py                  # URL routing
│   ├── views.py                 # View functions
│   ├── models.py                # Database models
│   └── ...
├── eye_blink_det/               # Eye blink detection module
│   ├── eyeblink.py              # Main detection script
│   ├── utils.py                 # Utility functions (EAR calculation)
│   ├── shape_predictor_68_face_landmarks.dat  # Facial landmarks (download separately)
│   └── UI/                      # Menu interface images
│       ├── main_menu/
│       ├── emergency_menu/
│       ├── message_menu/
│       └── food_menu/
├── templates/                   # HTML templates
├── static/                      # Static files (CSS, JS, images)
├── manage.py                    # Django management script
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

## 🔧 Configuration

### Email Notifications

The system uses an external gateway for email notifications. To configure:

1. Edit the `send_mail()` function in `eye_blink_det/eyeblink.py`
2. Update the gateway URL and parameters as needed
3. Alternatively, integrate with SMTP or other email services

### Database Configuration

By default, the project uses SQLite. To use MySQL or PostgreSQL:

1. Update `DATABASES` in `eyeblink_detection/settings.py`
2. Install the appropriate database driver
3. Run migrations again

### Customizing Menus

To add or modify menu options:

1. Update the UI images in `eye_blink_det/UI/` directories
2. Modify the blink count thresholds in `eyeblink.py`
3. Add new message handlers in the selection logic

## 🐛 Troubleshooting

### Common Issues

1. **dlib installation fails**:
   - Install CMake first
   - Ensure you have Visual Studio Build Tools (Windows) or build-essential (Linux)

2. **Camera not detected**:
   - Check if another application is using the camera
   - Try changing `cv2.VideoCapture(0)` to `cv2.VideoCapture(1)` or other indices

3. **Eye detection not working**:
   - Ensure good lighting conditions
   - Face the camera directly
   - The `shape_predictor_68_face_landmarks.dat` file must be in the correct location

4. **Text-to-speech not working**:
   - Windows: Should work out of the box
   - Linux: Install `espeak` or `festival`
   - Mac: Should work with built-in speech synthesis

### Debug Mode

To enable debug mode, set `DEBUG = True` in `eyeblink_detection/settings.py`

## 🔐 Security Notes

- **Change the default admin credentials** before deploying to production
- **Set `DEBUG = False`** in production
- **Update `SECRET_KEY`** in settings.py
- **Configure `ALLOWED_HOSTS`** with your domain
- **Use HTTPS** in production
- **Never commit `db.sqlite3`** to version control (contains user data)

## 📝 License

This project is open-source. Please respect the original authors' work and licensing terms.

## 👥 Contributors

- Project developed for assistive communication purposes
- Built with Django, OpenCV, and dlib

## 📧 Support

For issues, questions, or contributions, please open an issue on the GitHub repository.

## 🙏 Acknowledgments

- dlib library for facial landmark detection
- OpenCV for computer vision capabilities
- Django Software Foundation for the web framework
- All contributors and testers

---

**Note**: This system is designed as an assistive tool. Always ensure proper testing and validation before using in critical care scenarios.
