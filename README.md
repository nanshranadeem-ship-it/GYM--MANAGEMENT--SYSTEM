# Gym Management System

A beginner-friendly Gym Management System built with Python Flask, HTML, and CSS.

## Features
- Home page with gym highlights
- About page with equipment, team, and facilities
- Membership plans page
- Contact form (messages are saved in SQLite)
- Register and login (passwords are securely hashed)
- Logout

## Requirements
- Python 3.9 or newer
- VS Code (recommended)

## Run on Windows
1. Extract the ZIP file.
2. Open the extracted `Gym_Management_System` folder in VS Code.
3. Open Terminal > New Terminal.
4. (Optional) Create a virtual environment:
   `python -m venv venv`
5. Activate it:
   `venv\\Scripts\\activate`
6. Install Flask:
   `pip install -r requirements.txt`
7. Run:
   `python app.py`
8. Open this address in your browser:
   `http://127.0.0.1:5000`

The SQLite database file `gym.db` is created automatically when the app starts.

## GitHub
Upload the project files and folders (`app.py`, `requirements.txt`, `README.md`, `templates`, and `static`) to your GitHub repository. Do not upload your `venv` folder or personal database if it contains real user data.

## Note
This is an educational starter project. The login and registration features are for a local class demonstration, not a production gym service. Before real deployment, change the Flask secret key, turn off debug mode, and add production security settings.
