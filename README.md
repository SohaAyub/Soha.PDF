# Soha PDF – Word to PDF Converter

A modern web application that converts Microsoft Word (.doc/.docx) files into PDF documents quickly and securely.

This project was developed as part of a practical company task to demonstrate full-stack development skills using Python and Flask.

---

## Features

- Convert Word (.doc/.docx) files to PDF
- Clean and responsive user interface
- User Registration (Sign Up)
- User Login
- Password hashing for secure authentication
- SQLite database integration
- PDF download after successful conversion
- Loading animation during conversion
- Error handling and validation

---

## Tech Stack

### Frontend
- HTML5
- CSS3
- JavaScript

### Backend
- Python
- Flask

### Database
- SQLite

### Libraries
- Werkzeug
- SQLite3
- LibreOffice (Headless Mode)

---

## Project Structure

```
project/
│
├── app.py
├── database.py
├── database.db
│
├── templates/
│   ├── index.html
│   ├── login.html
│   └── signup.html
│
├── static/
│   ├── css/
│   ├── images/
│   └── js/
│
├── uploads/
├── converted/
│
├── utils/
│   └── converter.py
│
├── requirements.txt
└── README.md
```

---

## Installation

### Clone Repository

```bash
git clone https://github.com/yourusername/soha-pdf.git
```

### Open Project

```bash
cd soha-pdf
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Create Database

```bash
python database.py
```

### Run Application

```bash
python app.py
```

---

## Screens

- Home Page
- Login
- Registration
- Word Upload
- PDF Download

---

## Security

- Password hashing using Werkzeug
- User authentication
- SQLite database
- File validation
- Error handling

---

## Future Improvements

- Forgot Password
- Email Verification
- Multiple File Upload
- Drag & Drop Upload
- PDF Compression
- Merge PDF
- Split PDF
- Dashboard
- User Profile
- Conversion History

---

## Learning Outcomes

Through this project, I learned:

- Flask Routing
- Template Rendering
- SQLite Database Integration
- User Authentication
- Password Hashing
- File Upload Handling
- Word to PDF Conversion
- Session Management
- Responsive UI Design
- Error Handling

---

## Developed By

**Soha Ayub**

Software Engineering Student

Python | Flask | AI | Machine Learning | Data Science
