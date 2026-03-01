# CONFIG.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This is the CENTRAL CONFIGURATION file for the entire IVR system.
# All settings, paths, credentials, and constants are defined here.
# Other files import from this config instead of hardcoding values.
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: BASE PATHS
# ---------------------
# Define the root directory path (parent of this file)
# Define paths to:
# - data/ folder (for database, JSON files, models)
# - audio_prompts/ folder (for pre-recorded audio)
# - logs/ folder (for log files)
# - temp/ folder (for temporary recordings)
# - models/ folder (for ONNX ML models)
#
# Use os.path or pathlib to construct absolute paths
# Example: BASE_DIR = os.path.dirname(os.path.abspath(__file__))
#
# SECTION 2: SIP/PJSUA2 CONFIGURATION
# -----------------------------------
# Define SIP server settings:
# - SIP_SERVER: Your PBX/Asterisk server address (e.g., "192.168.1.100")
# - SIP_DOMAIN: SIP domain (often same as server)
# - SIP_USERNAME: Your SIP extension/username
# - SIP_PASSWORD: Your SIP password
# - SIP_PORT: SIP port (default 5060)
# - DISPLAY_NAME: Caller ID name to display
#
# These should be loaded from environment variables using python-dotenv
# Create a .env file in the root directory to store sensitive values
#
# SECTION 3: AUDIO CONFIGURATION
# ------------------------------
# Define audio settings:
# - AUDIO_SAMPLE_RATE: 8000 Hz (telephone quality)
# - AUDIO_CHANNELS: 1 (mono)
# - AUDIO_BITS: 16 (16-bit audio)
# - AUDIO_FORMAT: "wav" (WAV format)
# - PLAYBACK_TIMEOUT: 10 seconds max for audio playback
# - RECORDING_DURATION: 15 seconds max for symptom recording
# - RECORDING_SILENCE_THRESHOLD: Silence detection threshold
#
# SECTION 4: TIMEOUT CONFIGURATION
# --------------------------------
# Define timeout values (in seconds):
# - MENU_TIMEOUT: 15 seconds (total time at any menu)
# - DTMF_TIMEOUT: 5 seconds (time to press a key)
# - SPEECH_TIMEOUT: 10 seconds (time to start speaking)
# - NO_INPUT_RETRY: 3 (number of retries before action)
# - TRANSFER_TIMEOUT: 30 seconds (transfer to operator timeout)
#
# SECTION 5: DATABASE CONFIGURATION
# ---------------------------------
# Define database settings:
# - DATABASE_PATH: Path to SQLite database file
#   Example: os.path.join(DATA_DIR, "ivr_system.db")
# - DATABASE_TIMEOUT: 30 seconds (connection timeout)
# - POOL_SIZE: 5 (connection pool size, if using pooling)
#
# SECTION 6: LANGUAGE CONFIGURATION
# ---------------------------------
# Define supported languages:
# - SUPPORTED_LANGUAGES: ["hindi", "telugu", "english"]
# - LANGUAGE_CODES: {"hindi": "hi", "telugu": "te", "english": "en"}
# - DEFAULT_LANGUAGE: "english" (fallback if detection fails)
# - LANGUAGE_MENU_TIMEOUT: 10 seconds
#
# SECTION 7: SPEECH-TO-TEXT CONFIGURATION
# ---------------------------------------
# Define STT settings:
# - STT_PRIMARY: "vosk" (use Vosk offline STT first)
# - STT_FALLBACK: "google" (use Google Cloud STT if Vosk fails)
# - VOSK_MODEL_PATH: Path to Vosk models folder
# - VOSK_MODEL_HI: "vosk-model-hi-0.2.2" (Hindi model folder name)
# - VOSK_MODEL_TE: "vosk-model-small-te-0.4" (Telugu model folder name)
# - VOSK_MODEL_EN: "vosk-model-small-en-us-0.15" (English model folder name)
# - GOOGLE_CREDENTIALS: Path to Google Cloud credentials JSON (if using)
#
# SECTION 8: SPECIALIST CONFIGURATION
# -----------------------------------
# Define the 3 supported specialists:
# - SPECIALISTS: ["General Medicine", "Cardiology", "Orthopedics"]
# - SPECIALIST_CODES: {"1": "General Medicine", "2": "Cardiology", "3": "Orthopedics"}
# This is for manual specialist selection fallback
#
# SECTION 9: SLOT MANAGEMENT CONFIGURATION
# ----------------------------------------
# Define slot settings:
# - SLOT_DURATION: 15 (minutes per appointment slot)
# - SLOT_HOLD_DURATION: 300 (seconds to hold a slot during booking = 5 minutes)
# - SLOT_DAYS_AHEAD: 30 (how many days in advance to show slots)
# - SLOT_CLEANUP_INTERVAL: 300 (seconds between cleanup runs = 5 minutes)
# - MORNING_SHIFT_START: "09:00"
# - MORNING_SHIFT_END: "12:00"
# - AFTERNOON_SHIFT_START: "12:00"
# - AFTERNOON_SHIFT_END: "17:00"
# - EVENING_SHIFT_START: "17:00"
# - EVENING_SHIFT_END: "20:00"
#
# SECTION 10: LOGGING CONFIGURATION
# ---------------------------------
# Define logging settings:
# - LOG_LEVEL: "INFO" (DEBUG, INFO, WARNING, ERROR, CRITICAL)
# - LOG_FORMAT: Detailed format with timestamp, level, module, message
# - LOG_FILE_CALLS: Path to calls.log
# - LOG_FILE_ERRORS: Path to errors.log
# - LOG_FILE_APPOINTMENTS: Path to appointments.log
# - LOG_FILE_MAPPING: Path to mapping_decisions.log
# - LOG_MAX_SIZE: 10 MB (max size before rotation)
# - LOG_BACKUP_COUNT: 5 (number of backup logs to keep)
#
# SECTION 11: EMERGENCY CONFIGURATION
# -----------------------------------
# Define emergency settings:
# - EMERGENCY_KEYWORDS_PATH: Path to emergency_rules.json
# - EMERGENCY_TRANSFER_NUMBER: "108" (emergency services)
# - EMERGENCY_OPERATOR_EXTENSION: "911" (internal operator)
#
# SECTION 12: VISIT TYPE CONFIGURATION
# ------------------------------------
# Define visit types:
# - VISIT_TYPES: ["In-Person", "Video"]
# - VISIT_TYPE_CODES: {"1": "In-Person", "2": "Video"}
#
# SECTION 13: PATIENT CONFIGURATION
# ---------------------------------
# Define patient settings:
# - MOBILE_NUMBER_LENGTH: 10 (Indian mobile numbers)
# - MOBILE_PREFIX: ["6", "7", "8", "9"] (valid starting digits)
# - PATIENT_ID_PREFIX: "P" (patient IDs start with P)
# - DOCTOR_ID_PREFIX: "D" (doctor IDs start with D)
# - APPOINTMENT_ID_PREFIX: "APT" (appointment IDs start with APT)
#
# SECTION 14: ERROR HANDLING CONFIGURATION
# ----------------------------------------
# Define error handling:
# - MAX_RETRIES: 3 (max retries for failed operations)
# - ERROR_AUDIO_PATH: Path to error prompt audio
# - GENERIC_ERROR_MESSAGE: "Sorry, there was an error. Please try again."
#
# SECTION 15: DEBUG/DEVELOPMENT FLAGS
# -----------------------------------
# Define debug flags:
# - DEBUG_MODE: False (set True for development)
# - SKIP_SIP_AUTH: False (skip SIP authentication in debug)
# - MOCK_STT: False (use mock STT for testing)
# - MOCK_DATABASE: False (use in-memory database for testing)
# - LOG_AUDIO_EVENTS: True (log audio playback/recording events)
#
# HELPER FUNCTIONS TO IMPLEMENT:
# ==============================
#
# Function: load_from_env(key, default=None)
# - Load a configuration value from environment variables
# - Use python-dotenv to load from .env file
# - Return default if not found
#
# Function: validate_paths()
# - Check that all required directories exist
# - Create them if they don't exist
# - Log warnings if paths are invalid
#
# Function: get_audio_path(filename, language)
# - Construct full path to an audio file
# - Example: get_audio_path("welcome.wav", "hindi")
# - Returns: /path/to/audio_prompts/hindi/welcome.wav
#
# Function: get_vosk_model_path(language)
# - Construct full path to Vosk model for a language
# - Example: get_vosk_model_path("hindi")
# - Returns: /path/to/data/vosk_models/vosk-model-hi-0.2.2
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - All paths must be absolute (use os.path.abspath)
# - All sensitive data must come from environment variables
# - All settings must have sensible defaults
# - Configuration must be validated on startup
# - Missing directories must be created automatically
#
# ERROR HANDLING:
# ---------------
# - If .env file missing: Log warning, use defaults
# - If paths invalid: Create directories, log warning
# - If credentials missing: Log error, fail startup
# - If invalid values: Log error with details, fail startup
#
# TESTING CHECKLIST:
# ==================
# □ All paths resolve to absolute paths
# □ Environment variables load correctly
# □ Missing directories are created
# □ Default values work when .env missing
# □ Audio paths construct correctly
# □ Vosk model paths construct correctly
# □ All 15 sections implemented
# □ Helper functions work correctly
# □ Configuration validates on import
#
# INTEGRATION:
# ============
# Every other file in this system will import from config.py:
# - call_handler.py imports SIP settings
# - audio_player.py imports audio settings
# - db_setup.py imports database path
# - speech_to_text.py imports Vosk model paths
# - timeout_manager.py imports timeout values
# - etc.
#
# ENVIRONMENT VARIABLES (.env file):
# ==================================
# Create a .env.example file with:
# SIP_SERVER=localhost
# SIP_DOMAIN=localhost
# SIP_USERNAME=1001
# SIP_PASSWORD=your_password_here
# SIP_PORT=5060
# GOOGLE_CREDENTIALS=/path/to/credentials.json
#
# DOCUMENTATION:
# ==============
# - Add docstrings to all functions
# - Add comments explaining each setting
# - Include example values
# - Note which files use each setting
