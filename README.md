# 🤖 AI PDF Summariser

AI PDF Summariser is a Flask-based web application that extracts text from PDF files and uses Google Gemini AI to generate:

- 📄 Summary
- 📌 Key Points
- 🔑 Keywords
- ❓ FAQs

## Features

- Upload PDF documents
- AI-powered document analysis
- PDF statistics
- Responsive Glassmorphism UI
- Google Gemini AI integration
- Clean and modern interface

## Tech Stack

- Python
- Flask
- Google Gemini AI
- PyMuPDF
- Bootstrap 5
- HTML
- CSS
- JavaScript

## Installation

Clone the repository:

```bash
git clone https://github.com/yourusername/AI_PDF_Summariser.git
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file:

```env
GEMINI_API_KEY=YOUR_API_KEY
SECRET_KEY=YOUR_SECRET_KEY
```

Run:

```bash
python app.py
```

Open:

```
http://127.0.0.1:5000
```

## Folder Structure

```
AI_PDF_Summariser/
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
├── .env.example
│
├── static/
├── templates/
├── uploads/
├── outputs/
└── utils/
```

## Author

Ramagiri Anvitha