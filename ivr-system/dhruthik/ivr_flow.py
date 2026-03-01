# IVR_FLOW.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This is the MAIN IVR FLOW CONTROLLER. It orchestrates the entire call flow:
# - Language selection
# - Patient type selection (existing/new)
# - Patient identification or registration
# - Symptom collection
# - Emergency check
# - Specialist mapping
# - Handoff to booking engine
# - Call wrap-up
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: IVR FLOW CLASS
# -------------------------
# Create a class called IVRFlow with:
#
# __init__(self, config, language_loader, symptom_mapper, booking_engine)
# - Store config reference
# - Store language_loader reference (from shreya)
# - Store symptom_mapper reference (from this folder)
# - Store booking_engine reference (from rishitha)
# - Import necessary components from shreya:
#   - play_audio, collect_dtmf, record_voice from call_handler
#   - find_patient_by_mobile, register_patient from patient_manager
# - Initialize flow state variables
#
# SECTION 2: MAIN FLOW FUNCTION
# -----------------------------
# Implement the main entry point:
#
# run_ivr_flow(self, call_session: CallSession) -> None
# - This is the MAIN ENTRY POINT called by call_handler
# - Executes the complete 8-step IVR flow
# - Handles all exceptions gracefully
# - Ensures call always ends properly
#
# Flow overview:
# STEP 1: Language Selection
# STEP 2: Patient Type Selection
# STEP 3: Patient Identification/Registration
# STEP 4: Symptom Collection
# STEP 5: Emergency Check
# STEP 6: Specialist Mapping
# STEP 7: Booking (handoff to Rishitha's code)
# STEP 8: Call Wrap-up
#
# Each step has its own method (see below)
#
# SECTION 3: STEP 1 - LANGUAGE SELECTION
# --------------------------------------
# Implement:
#
# _step1_language_selection(self, call_session: CallSession) -> str or None
# - Plays language menu prompt
# - "For Hindi, press 1. For Telugu, press 2. For English, press 3."
# - Collects DTMF input (timeout: 10 seconds)
# - Maps key to language:
#   - "1" -> "hindi"
#   - "2" -> "telugu"
#   - "3" -> "english"
# - Stores selected_language in call_session
# - Logs language selection event
# - Returns selected language or None on timeout
# - On invalid key: Play "invalid option", retry (max 3 times)
# - On timeout: Use default language (english), log warning
#
# SECTION 4: STEP 2 - PATIENT TYPE SELECTION
# ------------------------------------------
# Implement:
#
# _step2_patient_type(self, call_session: CallSession) -> str or None
# - Plays patient type prompt
# - "Are you an existing patient or new patient?"
# - "Press 1 for Existing Patient"
# - "Press 2 for New Patient"
# - Collects DTMF input (timeout: 10 seconds)
# - Returns "existing" or "new" or None on timeout
# - On invalid key: Play error, retry (max 3 times)
# - On timeout: Default to "new" (safer option)
#
# SECTION 5: STEP 3 - PATIENT IDENTIFICATION
# ------------------------------------------
# Implement:
#
# _step3_patient_identification(self, call_session: CallSession,
#                                patient_type: str) -> dict or None
# - For existing patients:
#   - Prompt: "Please enter your 10-digit mobile number"
#   - Collect mobile via DTMF (10 digits, timeout: 15 seconds)
#   - Validate mobile format
#   - Look up patient in database
#   - If found: Return patient dict
#   - If not found: Play "not found", offer retry or new registration
#
# - For new patients:
#   - Prompt: "Let's register you. Please enter your mobile number"
#   - Collect mobile via DTMF
#   - Validate mobile format and uniqueness
#   - Prompt: "Please spell your name" (use TTS to collect)
#   - Actually: Just collect mobile, name not needed for IVR
#   - Register patient with mobile only
#   - Return patient dict with patient_id
#
# - Returns patient dict or None on failure
# - Stores patient_id in call_session
#
# SECTION 6: STEP 4 - SYMPTOM COLLECTION
# --------------------------------------
# Implement:
#
# _step4_symptom_collection(self, call_session: CallSession,
#                           patient: dict) -> str or None
# - Plays symptom collection prompt
# - "Please describe your symptoms in detail. You have 15 seconds."
# - Starts voice recording
# - Records for up to 15 seconds
# - Stops on silence or duration limit
# - Saves recording to temp file
# - Returns file path or None on failure
# - Logs recording event
# - On poor quality: Offer retry ("Recording is quiet, try again?")
#
# SECTION 7: STEP 5 - EMERGENCY CHECK
# -----------------------------------
# Implement:
#
# _step5_emergency_check(self, call_session: CallSession,
#                        symptoms_text: str) -> bool
# - Sends symptoms_text to emergency_checker
# - Calls: check_emergency(symptoms_text)
# - Returns True if emergency detected, False otherwise
#
# - If emergency detected:
#   - Play emergency prompt: "Your symptoms may indicate an emergency."
#   - "Please call 108 for immediate assistance."
#   - "Transferring you to emergency services..."
#   - Transfer call to emergency number (108)
#   - Log emergency detection
#   - Return True (call transferred, flow ends)
#
# - If no emergency:
#   - Continue to next step
#   - Return False
#
# SECTION 8: STEP 6 - SPECIALIST MAPPING
# --------------------------------------
# Implement:
#
# _step6_specialist_mapping(self, call_session: CallSession,
#                           symptoms_text: str) -> str or None
# - Sends symptoms_text to symptom_mapper
# - Calls: map_symptoms_to_specialist(symptoms_text, language)
# - Returns specialist name or None
#
# - Specialist mapping result includes:
#   - specialist: "General Medicine" / "Cardiology" / "Orthopedics"
#   - confidence: 0.0 to 1.0
#   - method: "keyword" / "snomed" / "ml" / "ensemble"
#
# - If confidence < threshold (0.5):
#   - Offer manual specialist selection
#   - Call _manual_specialist_selection()
#   - Return selected specialist
#
# - Log mapping decision
# - Store specialist in call_session
# - Return specialist name
#
# SECTION 9: STEP 7 - BOOKING HANDOFF
# -----------------------------------
# Implement:
#
# _step7_booking(self, call_session: CallSession,
#                patient: dict, specialist: str) -> str or None
# - Hands off to Rishitha's booking_engine
# - Calls: start_booking(patient_id, specialist, language)
# - Returns appointment_id or None
#
# - Booking flow (handled by booking_engine):
#   - Find available doctors
#   - Select date
#   - Select shift
#   - Select time slot
#   - Select visit type
#   - Confirm booking
#   - Generate appointment ID
#
# - Store appointment_id in call_session
# - Log booking event
# - Return appointment_id
#
# SECTION 10: STEP 8 - CALL WRAP-UP
# ---------------------------------
# Implement:
#
# _step8_wrapup(self, call_session: CallSession,
#               appointment_id: str) -> None
# - Plays confirmation prompt
# - "Your appointment has been booked successfully."
# - If appointment_id exists:
#   - "Your appointment ID is: "
#   - Speak appointment ID digit by digit
#   - Example: "A P T zero zero zero zero one"
#   - "Please note this ID for future reference."
#
# - Plays thank you message
# - "Thank you for calling. Goodbye."
#
# - Logs call completion
# - Ends call gracefully
#
# SECTION 11: MANUAL SPECIALIST SELECTION
# ---------------------------------------
# Implement fallback:
#
# _manual_specialist_selection(self, call_session: CallSession) -> str or None
# - Plays specialist menu
# - "Please select a specialist:"
# - "Press 1 for General Medicine"
# - "Press 2 for Cardiology"
# - "Press 3 for Orthopedics"
# - Collects DTMF input
# - Maps key to specialist
# - Returns selected specialist or None
#
# SECTION 12: ERROR HANDLING
# --------------------------
# Implement comprehensive error handling:
#
# _handle_flow_error(self, call_session: CallSession,
#                    step: str, error: Exception) -> None
# - Logs error with full details
# - Plays error prompt: "Sorry, there was an error."
# - Determines if flow can continue
# - If critical: End call gracefully
# - If recoverable: Retry step or skip to next
#
# _handle_timeout_at_step(self, call_session: CallSession,
#                         step: str) -> None
# - Handles timeout at any step
# - Logs timeout event
# - Plays timeout message
# - Determines next action based on step
#
# SECTION 13: FLOW STATE MANAGEMENT
# ---------------------------------
# Implement state tracking:
#
# _set_flow_state(self, call_session: CallSession,
#                 state: str) -> None
# - Sets current flow state
# - States: "language", "patient_type", "identification",
#           "symptoms", "emergency", "mapping", "booking", "wrapup"
# - Used by: Timeout manager, error recovery
#
# _get_flow_state(self, call_session: CallSession) -> str
# - Returns current flow state
# - Used by: Error handlers
#
# SECTION 14: FLOW STATISTICS
# ---------------------------
# Implement tracking:
#
# _log_flow_metrics(self, call_session: CallSession) -> None
# - Logs flow metrics at end of call
# - Includes:
#   - Total duration
#   - Time spent at each step
#   - Timeouts encountered
#   - Errors encountered
#   - Final outcome
# - Used by: Flow optimization
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Flow must handle all 8 steps sequentially
# - Each step must timeout gracefully
# - Errors must not crash the entire flow
# - Call must always end properly
# - All events must be logged
#
# ERROR HANDLING:
# ---------------
# - Step fails: Retry once, then skip or end
# - Timeout: Use default, continue flow
# - Database error: Log, use fallback, continue
# - STT error: Use fallback text, continue
# - Booking error: Apologize, end call
#
# LOGGING:
# ========
# Log all flow events:
# - "IVR flow started"
# - "Step 1: Language selected: {language}"
# - "Step 2: Patient type: {type}"
# - "Step 3: Patient identified: {patient_id}"
# - "Step 4: Symptoms recorded: {duration}s"
# - "Step 5: Emergency check: {result}"
# - "Step 6: Specialist mapped: {specialist}"
# - "Step 7: Booking completed: {appointment_id}"
# - "Step 8: Call wrap-up completed"
# - "IVR flow completed"
#
# TESTING CHECKLIST:
# ==================
# □ Language selection works
# □ Patient type selection works
# □ Existing patient lookup works
# □ New patient registration works
# □ Symptom recording works
# □ Emergency detection works
# □ Specialist mapping works
# □ Manual specialist selection works
# □ Booking handoff works
# □ Appointment confirmation works
# □ All timeouts handled
# □ All errors handled
# □ Call ends gracefully
#
# INTEGRATION:
# ============
# - call_handler.py calls run_ivr_flow()
# - shreya components used for audio, DTMF, recording
# - symptom_mapper.py used for specialist mapping
# - emergency_checker.py used for emergency detection
# - rishitha/booking_engine.py used for booking
#
# FLOW DIAGRAM:
# =============
# Start → Language → Patient Type → Identification → Symptoms →
# Emergency Check → Specialist Mapping → Booking → Wrap-up → End
#
# IMPORTANT NOTES:
# ================
# - This is the ORCHESTRATOR - it calls other components
# - Don't implement logic here - delegate to specialists
# - Handle all errors gracefully
# - Always end the call properly
# - Log everything for debugging
