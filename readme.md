# Historical Cipher Algorithms (Web Demo)

Educational web application demonstrating historical encryption algorithms.

## Implemented algorithms
- **Gronsfeld cipher** (numeric-key polyalphabetic substitution)
- **Keyword-based columnar transposition cipher**

## Features
- Encryption and decryption modes
- Support for **Russian and English alphabets**
- Built-in example texts for demonstration
- Clean web interface
- Separation into frontend and backend

## Tech stack
- **Backend:** Python, FastAPI
- **Frontend:** HTML, CSS, Vanilla JavaScript
- **API:** REST (JSON)




## How to run

### Backend
```powershell
cd backend
.\.venv\Scripts\Activate.ps1
uvicorn main:app --reload

Backend will be available at:

http://127.0.0.1:8000

### Frontend
cd frontend
python -m http.server 5500


Open in browser:

http://127.0.0.1:5500

Notes

This project is intended for educational and historical purposes.
The implemented ciphers are not cryptographically secure by modern standards.