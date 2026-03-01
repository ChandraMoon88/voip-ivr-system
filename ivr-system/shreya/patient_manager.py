# PATIENT_MANAGER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles all patient-related database operations:
# - Patient registration
# - Patient lookup by mobile number
# - Patient information updates
# - Patient validation
# - DTMF mobile number collection
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: PATIENT MANAGER CLASS
# --------------------------------
# Create a class called PatientManager with:
#
# __init__(self, config, db_setup, language_loader)
# - Store config reference
# - Store db_setup reference (for database connection)
# - Store language_loader reference
# - Define patient ID generation format
# - Define mobile number validation rules
#
# SECTION 2: PATIENT LOOKUP
# -------------------------
# Implement these methods:
#
# find_patient_by_mobile(self, mobile: str) -> dict or None
# - Searches database for patient with mobile number
# - Query: SELECT * FROM patients WHERE mobile = ?
# - Returns dict with patient data if found
# - Returns None if not found
# - Mobile number must be 10 digits
# - Used by: Patient identification flow
#
# find_patient_by_id(self, patient_id: str) -> dict or None
# - Searches database for patient by ID
# - Query: SELECT * FROM patients WHERE patient_id = ?
# - Returns dict with patient data if found
# - Returns None if not found
# - Used by: Appointment lookup
#
# get_patient_history(self, patient_id: str) -> list
# - Retrieves patient's appointment history
# - Query: SELECT * FROM appointments WHERE patient_id = ?
# - Returns list of appointment dicts
# - Sorted by date (most recent first)
# - Used by: Returning patient context
#
# SECTION 3: PATIENT REGISTRATION
# -------------------------------
# Implement these methods:
#
# register_patient(self, name: str, mobile: str,
#                  age: int = None, gender: str = None) -> str or None
# - Creates new patient record
# - Generates unique patient_id (P00001, P00002, etc.)
# - Validates mobile number (not duplicate)
# - Inserts into patients table
# - Returns patient_id if successful
# - Returns None on failure (duplicate mobile, etc.)
# - Logs "Patient registered: {patient_id}"
# - Used by: New patient registration
#
# _generate_patient_id(self) -> str
# - Generates next available patient_id
# - Query: SELECT MAX(patient_id) FROM patients
# - Increments number, zero-pads to 5 digits
# - Returns "P" + number (e.g., P00123)
#
# _validate_mobile_unique(self, mobile: str) -> bool
# - Checks if mobile number already registered
# - Query: SELECT COUNT(*) FROM patients WHERE mobile = ?
# - Returns True if unique (count = 0)
# - Returns False if duplicate
#
# SECTION 4: PATIENT UPDATES
# --------------------------
# Implement these methods:
#
# update_patient(self, patient_id: str, updates: dict) -> bool
# - Updates patient information
# - updates dict can contain:
#   - name: str
#   - age: int
#   - gender: str
#   - mobile: str (must still be unique)
# - Query: UPDATE patients SET ... WHERE patient_id = ?
# - Returns True if successful
# - Returns False if patient not found
# - Logs "Patient updated: {patient_id}"
# - Used by: Patient information updates
#
# update_patient_mobile(self, patient_id: str,
#                       new_mobile: str) -> bool
# - Updates patient's mobile number
# - Validates new mobile is unique
# - Returns True if successful
# - Returns False if duplicate or not found
# - Used by: Mobile number change
#
# SECTION 5: MOBILE NUMBER VALIDATION
# -----------------------------------
# Implement these methods:
#
# validate_mobile(self, mobile: str) -> bool
# - Validates mobile number format
# - Checks:
#   - Length = 10 digits
#   - All characters are digits
#   - First digit is 6, 7, 8, or 9 (Indian mobiles)
# - Returns True if valid format
# - Used by: DTMF mobile collection
#
# validate_mobile_complete(self, mobile: str) -> bool
# - Validates mobile is complete and valid
# - Checks format AND uniqueness
# - Returns True if valid and not registered
# - Used by: New patient registration
#
# format_mobile_for_display(self, mobile: str) -> str
# - Formats mobile number for display/speech
# - Example: "9876543210" -> "98 765 43 210"
# - Returns formatted string
# - Used by: Confirming mobile number
#
# SECTION 6: DTMF MOBILE COLLECTION
# ---------------------------------
# Implement these methods (use dtmf_collector):
#
# collect_mobile_via_dtmf(self, call_session: CallSession,
#                          timeout_seconds: int = 15) -> str or None
# - Collects 10-digit mobile number via DTMF
# - Validates each digit as entered
# - First digit must be 6/7/8/9
# - All digits must be 0-9
# - Times out after timeout_seconds
# - Returns mobile number if valid
# - Returns None on timeout or invalid
# - Used by: Patient identification menu
#
# confirm_mobile_via_dtmf(self, call_session: CallSession,
#                          mobile: str) -> bool
# - Confirms mobile number with patient
# - Plays back mobile number
# - Asks "Press 1 for Yes, 2 for No"
# - Returns True if confirmed
# - Returns False if denied
# - Used by: Ensuring accuracy
#
# SECTION 7: PATIENT GREETING
# ---------------------------
# Implement these methods:
#
# greet_returning_patient(self, call_session: CallSession,
#                         patient: dict) -> None
# - Greets returning patient by name
# - Uses patient's name from dict
# - Plays "Welcome back, {name}"
# - Uses TTS for name pronunciation
# - Used by: Returning patient flow
#
# get_patient_greeting(self, patient: dict,
#                      language: str) -> str
# - Generates greeting text for patient
# - Example: "Welcome back, Rajesh Kumar"
# - Returns greeting text
# - Used by: TTS generation
#
# SECTION 8: PATIENT STATISTICS
# -----------------------------
# Implement these methods:
#
# get_patient_count(self) -> int
# - Returns total number of patients
# - Query: SELECT COUNT(*) FROM patients
# - Used by: System statistics
#
# get_new_patients_count(self, days: int = 7) -> int
# - Returns new patients in last N days
# - Query: SELECT COUNT(*) FROM patients
#         WHERE created_at >= date('now', '-7 days')
# - Used by: Growth tracking
#
# get_patient_by_gender(self) -> dict
# - Returns patient count by gender
# - Query: SELECT gender, COUNT(*) FROM patients GROUP BY gender
# - Returns dict: {'M': count, 'F': count, 'O': count}
# - Used by: Demographics
#
# SECTION 9: PATIENT SEARCH
# -------------------------
# Implement these methods:
#
# search_patients(self, name_fragment: str,
#                 limit: int = 10) -> list
# - Searches patients by name
# - Query: SELECT * FROM patients
#         WHERE name LIKE ? LIMIT ?
# - Returns list of matching patients
# - Used by: Operator assistance
#
# get_recent_patients(self, limit: int = 10) -> list
# - Returns most recent patients
# - Query: SELECT * FROM patients
#         ORDER BY created_at DESC LIMIT ?
# - Returns list of patient dicts
# - Used by: Recent callers
#
# SECTION 10: PATIENT DATA EXPORT
# -------------------------------
# Implement these methods:
#
# export_patient_data(self, patient_id: str) -> dict
# - Exports complete patient data
# - Includes:
#   - Patient info
#   - Appointment history
#   - Waitlist status
# - Returns comprehensive dict
# - Used by: Data export, backup
#
# anonymize_patient(self, patient_id: str) -> bool
# - Anonymizes patient data (for GDPR compliance)
# - Sets name to "Anonymous"
# - Removes mobile number
# - Keeps appointments for statistics
# - Returns True if successful
# - Used by: Privacy compliance
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Mobile numbers must be unique
# - Patient IDs must be unique
# - All operations must be transactional
# - Mobile validation must follow Indian format
# - Patient data must be protected
#
# ERROR HANDLING:
# ---------------
# - Duplicate mobile: Return None, log warning
# - Patient not found: Return None, don't log (normal)
# - Database error: Log error, return None
# - Invalid mobile format: Return False, allow retry
#
# SECURITY:
# =========
# - Use parameterized queries (prevent SQL injection)
# - Never log full patient data
# - Protect mobile numbers (sensitive data)
# - Anonymize data for exports
#
# LOGGING:
# ========
# Log all patient events:
# - "Patient registered: {patient_id}, mobile: {mobile_hash}"
# - "Patient lookup: mobile {mobile_hash}, found={status}"
# - "Patient updated: {patient_id}"
# - "Patient registration failed: {reason}"
#
# Note: Hash mobile number in logs (don't log plain)
#
# TESTING CHECKLIST:
# ==================
# □ Patient lookup by mobile works
# □ Patient lookup by ID works
# □ Patient registration works
# □ Duplicate mobile rejected
# □ Patient updates work
# □ Mobile validation correct
# □ DTMF mobile collection works
# □ Mobile confirmation works
# □ Returning patient greeting works
# □ Patient statistics accurate
# □ Patient search works
# □ Data export works
#
# INTEGRATION:
# ============
# - ivr_flow.py uses find_patient_by_mobile()
# - ivr_flow.py uses register_patient()
# - dtmf_collector.py used by collect_mobile_via_dtmf()
# - audio_player.py used for name pronunciation
# - booking_engine.py uses find_patient_by_id()
#
# PATIENT ID FORMAT:
# ==================
# Prefix: "P"
# Number: Zero-padded to 5 digits
# Examples: P00001, P00002, ..., P99999
#
# MOBILE NUMBER FORMAT:
# =====================
# Length: 10 digits
# First digit: 6, 7, 8, or 9
# Examples: 9876543210, 8765432109, 7654321098
# Format: Indian mobile number format
#
# GENDER VALUES:
# ==============
# 'M' - Male
# 'F' - Female
# 'O' - Other
#
# IMPORTANT NOTES:
# ================
# - Mobile number is primary identifier (easy to remember)
# - Patient ID is internal (for database relationships)
# - Always validate mobile before registration
# - Use transactions for multi-step operations
# - Close database connections after use
# - Never log sensitive patient data in plain text
