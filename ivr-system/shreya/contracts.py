# CONTRACTS.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file defines the PUBLIC API function signatures that other team members
# will use to integrate with Shreya's code. It serves as a CONTRACT between
# the three parts of the system.
#
# WHAT TO IMPLEMENT:
#
# This file should contain ONLY function signatures (stubs) and type hints.
# No implementation logic goes here - just the interface definitions.
# Use Python's typing module for type hints.
#
# SECTION 1: TYPE DEFINITIONS
# ---------------------------
# Define custom types for clarity:
# - PatientData: TypedDict or dataclass with patient fields
# - CallSession: TypedDict or dataclass with call session info
# - LanguageCode: Literal["hindi", "telugu", "english"]
# - VisitType: Literal["In-Person", "Video"]
# - ShiftType: Literal["morning", "afternoon", "evening"]
#
# PatientData should include:
# - patient_id: str
# - name: str
# - mobile: str
# - age: int
# - gender: str
# - created_at: datetime
# - updated_at: datetime
#
# CallSession should include:
# - call_id: str (unique call identifier)
# - selected_language: LanguageCode
# - patient_id: str or None
# - start_time: datetime
# - current_menu: str
# - collected_data: dict (temporary storage during call)
#
# SECTION 2: AUDIO PLAYER CONTRACTS
# ---------------------------------
# Define these function signatures:
#
# play_audio(call_session: CallSession, audio_filename: str) -> bool
# - Plays an audio file to the caller
# - Returns True if successful, False on failure
# - Used by: All IVR flow components
#
# speak_text(call_session: CallSession, text: str, language: LanguageCode) -> bool
# - Converts text to speech and plays it
# - Uses gTTS or pyttsx3 for dynamic audio
# - Returns True if successful, False on failure
# - Used by: Speaking appointment IDs, names, times
#
# play_digits(call_session: CallSession, digits: str) -> bool
# - Plays each digit as a separate audio file
# - Example: "123" plays "one", "two", "three"
# - Returns True if successful, False on failure
# - Used by: Speaking phone numbers, appointment IDs
#
# SECTION 3: DTMF COLLECTION CONTRACTS
# ------------------------------------
# Define these function signatures:
#
# collect_dtmf(call_session: CallSession, timeout_seconds: int, max_digits: int = 1) -> str or None
# - Collects DTMF (keypad) input from caller
# - Waits up to timeout_seconds
# - Returns the pressed key(s) as string, or None on timeout
# - Used by: Language selection, menu navigation
#
# collect_mobile_number(call_session: CallSession, timeout_seconds: int = 15) -> str or None
# - Collects 10-digit mobile number via DTMF
# - Validates each digit as entered
# - Returns mobile number as string, or None on timeout/failure
# - Used by: Patient identification
#
# SECTION 4: VOICE RECORDING CONTRACTS
# ------------------------------------
# Define these function signatures:
#
# record_voice(call_session: CallSession, save_path: str, max_duration_seconds: int = 15) -> str or None
# - Records caller's voice (for symptom description)
# - Saves to save_path as WAV file
# - Stops after max_duration_seconds or on silence
# - Returns path to saved file, or None on failure
# - Used by: Symptom collection
#
# check_audio_quality(file_path: str) -> dict
# - Analyzes recorded audio quality
# - Returns dict with: duration, silence_ratio, volume_level, is_usable
# - Used by: Validating symptom recordings
#
# SECTION 5: PATIENT MANAGER CONTRACTS
# ------------------------------------
# Define these function signatures:
#
# find_patient_by_mobile(mobile: str) -> PatientData or None
# - Searches database for patient with given mobile number
# - Returns PatientData if found, None otherwise
# - Used by: Patient identification flow
#
# create_patient(patient_data: PatientData) -> str or None
# - Creates new patient record in database
# - Returns patient_id if successful, None on failure
# - Used by: New patient registration
#
# update_patient(patient_id: str, updates: dict) -> bool
# - Updates existing patient record
# - Returns True if successful, False on failure
# - Used by: Updating patient information
#
# validate_mobile(mobile: str) -> bool
# - Validates mobile number format (10 digits, valid prefix)
# - Returns True if valid, False otherwise
# - Used by: Mobile number entry validation
#
# SECTION 6: DATABASE CONTRACTS
# -----------------------------
# Define these function signatures:
#
# initialize_database() -> bool
# - Creates all database tables if they don't exist
# - Returns True if successful, False on failure
# - Used by: main.py on startup
#
# get_database_connection() -> sqlite3.Connection
# - Returns a database connection object
# - Use context manager for automatic cleanup
# - Used by: All database operations
#
# close_database() -> None
# - Closes all database connections
# - Called on shutdown
# - Used by: main.py on shutdown
#
# SECTION 7: CALL HANDLER CONTRACTS
# ---------------------------------
# Define these function signatures:
#
# start_pjsua2() -> None
# - Initializes PJSUA2 library
# - Registers with SIP server
# - Starts listening for incoming calls
# - This function blocks (runs indefinitely)
# - Used by: main.py
#
# stop_pjsua2() -> None
# - Unregisters from SIP server
# - Cleans up PJSUA2 resources
# - Used by: main.py on shutdown
#
# get_active_call_session(call_id: str) -> CallSession or None
# - Returns the call session for an active call
# - Used by: Other components to access call state
#
# SECTION 8: TIMEOUT MANAGER CONTRACTS
# ------------------------------------
# Define these function signatures:
#
# start_menu_timeout(call_session: CallSession, tier: int = 1) -> None
# - Starts a timeout timer for a menu
# - Tier 1: First warning (5 sec)
# - Tier 2: Second warning (5 sec)
# - Tier 3: Final action (5 sec)
# - Used by: All menu screens
#
# cancel_timeout(call_session: CallSession) -> None
# - Cancels an active timeout timer
# - Called when user provides input
# - Used by: All menu screens
#
# handle_timeout_action(call_session: CallSession) -> str
# - Returns the action to take on timeout
# - Options: "retry", "transfer_to_operator", "end_call"
# - Used by: IVR flow controller
#
# SECTION 9: CALL LOGGER CONTRACTS
# --------------------------------
# Define these function signatures:
#
# log_call_event(call_id: str, event_type: str, details: dict) -> None
# - Logs a call event to calls.log
# - event_type: "call_started", "language_selected", "menu_entered", etc.
# - Used by: All components for call tracking
#
# log_error(module: str, error: Exception, context: dict) -> None
# - Logs an error to errors.log
# - Includes stack trace and context
# - Used by: All components for error tracking
#
# log_appointment_event(appointment_id: str, event_type: str, details: dict) -> None
# - Logs appointment events to appointments.log
# - event_type: "created", "confirmed", "cancelled", etc.
# - Used by: Booking engine
#
# SECTION 10: LANGUAGE LOADER CONTRACTS
# -------------------------------------
# Define these function signatures:
#
# get_language_code(language_name: str) -> str
# - Converts language name to code
# - Example: "hindi" -> "hi"
# - Returns language code
#
# get_language_name(language_code: str) -> str
# - Converts language code to name
# - Example: "hi" -> "hindi"
# - Returns language name
#
# get_audio_files_for_language(language: str) -> list
# - Returns list of available audio files for a language
# - Used by: Audio player to verify files exist
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - All function signatures must have complete type hints
# - All parameters must have default values where appropriate
# - All return types must be specified (including None)
# - Use Union types where return can be multiple types
# - Include docstrings for every function
#
# DOCUMENTATION REQUIREMENTS:
# ===========================
# Each function signature must include:
# - One-line description of what it does
# - Parameter descriptions (what each parameter is for)
# - Return value description (what it returns)
# - Example usage (optional but helpful)
# - Which files call this function
#
# ERROR HANDLING:
# ---------------
# - Document which exceptions each function can raise
# - Document return values for error cases (None, False, etc.)
# - Document retry behavior if applicable
#
# TESTING CHECKLIST:
# ==================
# □ All function signatures have type hints
# □ All functions have docstrings
# □ Type definitions are complete
# □ Contracts match implementation in other files
# □ No implementation logic (signatures only)
# □ All parameters documented
# □ All return values documented
#
# INTEGRATION NOTES:
# ==================
# - Dhruthik imports from this file to use Shreya's functions
# - Rishitha imports from this file to use Shreya's functions
# - main.py imports from this file for initialization
# - Changes to signatures must be reflected in implementation
#
# VERSION CONTROL:
# ================
# - Add version number to this file (e.g., CONTRACT_VERSION = "1.0")
# - Document breaking changes in comments
# - Keep backward compatibility when possible
