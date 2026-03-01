# Medical IVR System

Interactive Voice Response (IVR) system for medical appointment booking. Supports Hindi, Telugu, and English.

## Quick Start (Linux/WSL2)

### Prerequisites
Ensure these system packages are installed:
```bash
sudo apt-get install -y python3-dev python3-pip python3-venv
sudo apt-get install -y portaudio19-dev libpjsip-dev ffmpeg espeak-ng
```

### Setup
```bash
# Create/activate virtual environment (if not already done)
python3 -m venv venv
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Configure environment
cp .env.example .env
nano .env  # Edit SIP credentials

# Run
python main.py
```

## Project Structure
```
ivr-system/
├── shreya/          # Call handling, audio, database
├── dhruthik/        # IVR flow, symptom mapping
├── rishitha/        # Booking engine, slots
├── data/            # Database, models
├── audio_prompts/   # Language prompts
├── logs/            # System logs
├── temp/            # Temporary files
├── main.py          # Entry point
├── app.py           # FastAPI web interface
├── requirements.txt # Dependencies
└── .env.example     # Config template
```

## Call Flow
1. Language Selection (Hindi/Telugu/English)
2. Patient Type (Existing/New)
3. Patient Identification (Mobile number)
4. Symptom Collection (Voice recording)
5. Emergency Check
6. Specialist Mapping
7. Doctor/Slot Selection
8. Appointment Confirmation

## Configuration

Edit `.env`:
```
SIP_SERVER=localhost
SIP_USERNAME=1001
SIP_PASSWORD=your_password
DATABASE_PATH=./data/ivr_system.db
LOG_LEVEL=INFO
```

## Requirements
- Python 3.8+
- SIP/PBX Server (Asterisk/FreePBX)
- Vosk models (download separately)
- Audio prompts (3 languages)

## Troubleshooting

**PJSUA2 import error:**
```bash
sudo apt-get install -y libpjsip-dev
pip install python-pjsua2 --no-cache-dir
```

**PyAudio error:**
```bash
sudo apt-get install -y portaudio19-dev
pip install pyaudio --no-cache-dir
```

**Database locked:**
```bash
# Enable WAL mode (handled in db_setup.py)
# Or check for processes using the database
```
