# DTMF_COLLECTOR.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles all DTMF (Dual-Tone Multi-Frequency) input collection:
# - Collecting single key presses
# - Collecting multi-digit sequences
# - Collecting mobile numbers (10 digits)
# - Validating DTMF input
# - Timeout handling
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: DTMF COLLECTOR CLASS
# -------------------------------
# Create a class called DTMFCollector with:
#
# __init__(self, config, call_handler)
# - Store config reference
# - Store call_handler reference
# - Define valid DTMF keys: 0-9, *, #, A, B, C, D
# - Set up DTMF event queue
# - Initialize DTMF buffer
#
# _clear_dtmf_buffer(self) -> None
# - Clears the DTMF buffer
# - Called before starting new collection
#
# _add_to_buffer(self, digit: str) -> None
# - Adds received digit to buffer
# - Thread-safe operation (use lock)
#
# SECTION 2: SINGLE KEY COLLECTION
# --------------------------------
# Implement these methods:
#
# collect_single_key(self, call_session: CallSession, 
#                    timeout_seconds: int) -> str or None
# - Waits for a single DTMF key press
# - Times out after timeout_seconds
# - Returns the pressed key as string ("1", "2", etc.)
# - Returns None on timeout
# - Clears buffer before waiting
# - Used by: Language selection, yes/no menus
#
# _wait_for_dtmf_event(self, timeout_seconds: int) -> str or None
# - Internal method to wait for DTMF
# - Uses threading.Event or queue with timeout
# - Returns digit when received
# - Returns None on timeout
# - Blocks until digit received or timeout
#
# SECTION 3: MULTI-DIGIT COLLECTION
# ---------------------------------
# Implement these methods:
#
# collect_digits(self, call_session: CallSession, 
#                expected_length: int, timeout_seconds: int) -> str or None
# - Collects multiple digits (e.g., PIN, code)
# - Waits for expected_length digits
# - Times out after timeout_seconds total
# - Returns collected digits as string
# - Returns None on timeout or invalid input
# - Validates each digit as entered
# - Used by: Short codes, extensions
#
# collect_with_termination(self, call_session: CallSession,
#                          max_digits: int, timeout_seconds: int,
#                          terminate_key: str = "#") -> str or None
# - Collects digits until terminate_key pressed
# - Maximum of max_digits digits
# - Times out after timeout_seconds
# - Returns collected digits (without terminate key)
# - Returns None on timeout
# - Used by: Variable-length input
#
# SECTION 4: MOBILE NUMBER COLLECTION
# -----------------------------------
# Implement mobile-specific collection:
#
# collect_mobile_number(self, call_session: CallSession,
#                       timeout_seconds: int = 15) -> str or None
# - Collects 10-digit mobile number
# - Validates each digit as entered:
#   - Must be 0-9
#   - First digit must be 6, 7, 8, or 9 (Indian mobiles)
# - Times out after timeout_seconds
# - Returns mobile number as string
# - Returns None on timeout or invalid input
# - Plays confirmation after collection
# - Used by: Patient identification
#
# _validate_mobile_digit(self, digit: str, position: int) -> bool
# - Validates a single digit at given position
# - Position 0: Must be 6, 7, 8, or 9
# - Positions 1-9: Must be 0-9
# - Returns True if valid, False otherwise
# - Used by: Mobile number validation
#
# confirm_mobile_number(self, call_session: CallSession, 
#                       mobile: str) -> bool
# - Plays back collected mobile number
# - Asks "Did we get that right? Press 1 for Yes, 2 for No"
# - Returns True if confirmed, False otherwise
# - Used by: Ensuring accuracy
#
# SECTION 5: MENU NAVIGATION
# --------------------------
# Implement menu input methods:
#
# collect_menu_choice(self, call_session: CallSession,
#                     valid_options: list, timeout_seconds: int) -> str or None
# - Collects menu choice from valid options
# - Example: valid_options = ["1", "2", "3"]
# - Times out after timeout_seconds
# - Returns selected option
# - Returns None on timeout or invalid input
# - Plays "invalid option" on wrong input
# - Used by: All menu selections
#
# collect_with_retry(self, call_session: CallSession,
#                    max_retries: int, timeout_seconds: int) -> str or None
# - Collects input with retry on invalid
# - Retries up to max_retries times
# - Returns valid input or None
# - Used by: Critical input collection
#
# SECTION 6: YES/NO COLLECTION
# ----------------------------
# Implement binary choice methods:
#
# collect_yes_no(self, call_session: CallSession,
#                timeout_seconds: int) -> bool or None
# - Collects yes/no response
# - "Press 1 for Yes, Press 2 for No"
# - Returns True for Yes, False for No
# - Returns None on timeout
# - Used by: Confirmations, consent
#
# collect_confirmation(self, call_session: CallSession,
#                      prompt_audio: str, timeout_seconds: int) -> bool
# - Plays confirmation prompt
# - Collects yes/no response
# - Returns True if confirmed
# - Used by: Booking confirmation
#
# SECTION 7: TIMEOUT HANDLING
# ---------------------------
# Implement timeout methods:
#
# _start_timeout_timer(self, timeout_seconds: int) -> None
# - Starts a timer for timeout
# - Uses threading.Timer
# - Signals timeout event when expires
#
# _cancel_timeout_timer(self) -> None
# - Cancels active timeout timer
# - Called when input received
#
# _handle_timeout(self) -> None
# - Called when timeout occurs
# - Logs timeout event
# - Signals timeout event
#
# SECTION 8: INPUT VALIDATION
# ---------------------------
# Implement validation methods:
#
# _is_valid_dtmf(self, digit: str) -> bool
# - Checks if digit is valid DTMF
# - Valid: 0-9, *, #, A-D
# - Returns True if valid
#
# _is_numeric_digit(self, digit: str) -> bool
# - Checks if digit is numeric (0-9)
# - Returns True if numeric
# - Used by: Number-only inputs
#
# _matches_pattern(self, digits: str, pattern: str) -> bool
# - Validates digits against pattern
# - Pattern examples: "##########" (10 digits)
# - Returns True if matches
#
# SECTION 9: ERROR HANDLING
# -------------------------
# Implement error methods:
#
# _handle_invalid_input(self, call_session: CallSession) -> None
# - Plays "invalid option" prompt
# - Logs invalid input event
# - Increments retry counter
#
# _handle_timeout_input(self, call_session: CallSession) -> None
# - Plays "no input received" prompt
# - Logs timeout event
# - Determines next action (retry/transfer/end)
#
# _handle_collection_error(self, error: Exception) -> None
# - Logs collection error
# - Cleans up resources
# - Re-raises if fatal
#
# SECTION 10: ADVANCED FEATURES
# -----------------------------
# Implement advanced collection:
#
# collect_with_echo(self, call_session: CallSession,
#                   expected_length: int, timeout_seconds: int) -> str or None
# - Echoes each digit as pressed
# - "You pressed: 9... 8... 7..."
# - Used by: Long number confirmation
#
# collect_with_correction(self, call_session: CallSession,
#                         expected_length: int, timeout_seconds: int) -> str or None
# - Allows correction with * key
# - * deletes last digit
# - Used by: Input with error correction
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Must detect DTMF within 100ms
# - Must handle rapid key presses
# - Must debounce (ignore duplicates within 50ms)
# - Must work with poor line quality
# - Must timeout gracefully
#
# ERROR HANDLING:
# ---------------
# - Invalid digit: Play error, allow retry
# - Timeout: Play message, determine next action
# - Call disconnected: Stop collection, cleanup
# - DTMF detection fails: Use fallback method
#
# THREADING:
# ==========
# - DTMF collection runs in call thread
# - Use threading.Event for signaling
# - Use queue.Queue for thread-safe digit storage
# - Timer runs in separate thread
#
# LOGGING:
# ========
# Log all DTMF events:
# - "DTMF collection started: {type}"
# - "DTMF received: {digit}"
# - "DTMF timeout: no input received"
# - "DTMF invalid: {digit} not in {valid_options}"
# - "DTMF collection completed: {result}"
#
# TESTING CHECKLIST:
# ==================
# □ Single key collection works
# □ Multi-digit collection works
# □ Mobile number collection validates correctly
# □ Menu choice validation works
# □ Yes/no collection works
# □ Timeout handling works
# □ Invalid input handling works
# □ Echo feature works
# □ Correction feature works
# □ All errors logged
#
# INTEGRATION:
# ============
# - call_handler.py uses collect_single_key()
# - ivr_flow.py uses collect_menu_choice()
# - patient_manager.py uses collect_mobile_number()
# - booking_engine.py uses collect_confirmation()
#
# DTMF STANDARDS:
# ===============
# Frequencies (Hz):
# 1209  1336  1477  1633
# 697    1     2     3     A
# 770    4     5     6     B
# 852    7     8     9     C
# 941    *     0     #     D
#
# For IVR, primarily use: 0-9, *, #
#
# TIMING:
# =======
# - Digit duration: 50-100ms minimum
# - Gap between digits: 100-200ms
# - Timeout: 5-15 seconds (configurable)
# - Debounce: 50ms (ignore rapid duplicates)
#
# IMPORTANT NOTES:
# ================
# - DTMF detection depends on audio quality
# - Some phones send DTMF as audio, some as signaling
# - Test with multiple phone types
# - Handle both in-band and out-of-band DTMF
# - Consider line noise affecting detection
