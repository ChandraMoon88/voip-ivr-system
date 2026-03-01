# CALL_HANDLER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This is the CORE SIP COMMUNICATION file. It handles:
# - PJSUA2 library initialization
# - SIP account registration
# - Incoming call answering
# - Call state management
# - Routing calls to IVR flow
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: PJSUA2 INITIALIZATION
# --------------------------------
# Create a class called PJSUA2Handler with:
#
# __init__(self, config)
# - Store config reference
# - Initialize PJSUA2 endpoint
# - Create PJSUA2 account
# - Set up callback handlers
#
# _init_endpoint(self) -> None
# - Create EpConfig (endpoint configuration)
# - Set up logging for PJSUA2
# - Configure media settings (8kHz, mono)
# - Create and initialize the endpoint
# - Log "PJSUA2 endpoint initialized"
#
# _create_account(self) -> None
# - Create AccountConfig with SIP credentials from config
# - Set server URI: "sip:{SIP_SERVER}:{SIP_PORT}"
# - Set username/password from config
# - Register the account
# - Log "Account registered: {username}@{domain}"
# - Handle registration failures (exit if fails)
#
# SECTION 2: ACCOUNT CLASS
# ------------------------
# Create a class called MyAccount (inherits from pjsua2.Account):
#
# __init__(self, handler: PJSUA2Handler)
# - Store reference to handler
# - Initialize call counter
#
# onIncomingCall(self, call_id: int) -> None
# - Called when incoming call arrives
# - Create MyCall object with call_id
# - Answer the call automatically
# - Log "Incoming call answered: {call_id}"
# - Start IVR flow by calling process_call()
#
# onRegState(self, state: AccountRegState) -> None
# - Called when registration state changes
# - Log registration success/failure
# - Handle re-registration if needed
#
# SECTION 3: CALL CLASS
# ---------------------
# Create a class called MyCall (inherits from pjsua2.Call):
#
# __init__(self, account: MyAccount, call_id: int)
# - Store account reference
# - Store call_id
# - Initialize call state variables
# - Create CallSession object (from contracts.py)
# - Set call state to "active"
#
# onCallState(self, call_state: CallInfo) -> None
# - Called when call state changes
# - Handle different states:
#   - PJSIP_INV_STATE_EARLY: Call ringing
#   - PJSIP_INV_STATE_CONFIRMED: Call answered
#   - PJSIP_INV_STATE_DISCONNECTED: Call ended
# - Log state changes
# - Clean up resources on disconnect
#
# onCallMediaState(self, media_info: CallInfo) -> None
# - Called when media state changes
# - Connect audio ports for playback/recording
# - Set up audio streaming
# - Log "Media state connected"
#
# onCallDTMFDigit(self, digit: str) -> None
# - Called when caller presses a key
# - Store digit in DTMF buffer
# - Signal DTMF event (for collect_dtmf to wait on)
# - Log "DTMF received: {digit}"
#
# SECTION 4: CALL PROCESSING
# --------------------------
# Implement the main call processing logic:
#
# process_call(self, call: MyCall) -> None
# - This is the MAIN ENTRY POINT for call handling
# - STEP 1: Log call start event
# - STEP 2: Play welcome audio
# - STEP 3: Play language menu
# - STEP 4: Collect language selection (DTMF)
# - STEP 5: Store selected_language in call session
# - STEP 6: Call Dhruthik's run_ivr_flow() function
#           Pass: call_session, selected_language
# - STEP 7: Wait for IVR flow to complete
# - STEP 8: Play thank you message
# - STEP 9: End call gracefully
# - STEP 10: Log call end event
#
# IMPORTANT: This function should:
# - Be called after incoming call is answered
# - Run in a separate thread (non-blocking)
# - Handle all exceptions gracefully
# - Never crash the entire SIP server
#
# SECTION 5: AUDIO OPERATIONS
# ---------------------------
# Implement audio methods for the call:
#
# play_audio_to_caller(self, call: MyCall, audio_path: str) -> bool
# - Opens WAV file
# - Streams audio to call's audio port
# - Waits for playback to complete
# - Returns True if successful, False on failure
# - Used by: All IVR prompts
#
# record_from_caller(self, call: MyCall, save_path: str, 
#                    duration_seconds: int) -> bool
# - Opens file for writing
# - Records audio from call's audio port
# - Stops after duration or silence
# - Returns True if successful, False on failure
# - Used by: Symptom recording
#
# collect_dtmf_from_call(self, call: MyCall, timeout_seconds: int) -> str or None
# - Waits for DTMF digit
# - Times out after timeout_seconds
# - Returns pressed digit or None
# - Used by: Menu navigation
#
# SECTION 6: SERVER LIFECYCLE
# ---------------------------
# Implement server lifecycle methods:
#
# start(self) -> None
# - Initialize endpoint
# - Create account
# - Start PJSUA2 main loop (blocking)
# - Log "SIP server started, waiting for calls..."
# - This method runs indefinitely
#
# stop(self) -> None
# - Unregister account
# - Hang up all active calls
# - Destroy endpoint
# - Log "SIP server stopped"
#
# is_running(self) -> bool
# - Returns True if server is running
# - Used by: Health checks
#
# SECTION 7: ERROR HANDLING
# -------------------------
# Implement comprehensive error handling:
#
# handle_pjsua_error(self, error: Exception, context: str) -> None
# - Logs PJSUA2-specific errors
# - Includes context (what operation failed)
# - Attempts recovery if possible
# - Re-raises if fatal
#
# handle_call_failure(self, call: MyCall, reason: str) -> None
# - Handles individual call failures
# - Plays error message to caller
# - Ends call gracefully
# - Logs failure reason
#
# handle_registration_failure(self, error: Exception) -> None
# - Handles SIP registration failures
# - Logs detailed error
# - Attempts retry (up to 3 times)
# - Exits if all retries fail
#
# SECTION 8: THREAD MANAGEMENT
# ----------------------------
# Implement thread management:
#
# _start_call_thread(self, call: MyCall) -> None
# - Starts a new thread for each incoming call
# - Ensures call processing doesn't block SIP server
# - Thread runs process_call() function
# - Thread name includes call_id for debugging
#
# _cleanup_threads(self) -> None
# - Waits for all call threads to finish
# - Called on shutdown
# - Timeout after 30 seconds
#
# SECTION 9: CALL SESSION MANAGEMENT
# ----------------------------------
# Implement session tracking:
#
# create_call_session(self, call: MyCall) -> CallSession
# - Creates new CallSession object
# - Generates unique call_id (UUID)
# - Sets start_time to now
# - Initializes collected_data dict
# - Stores in active_sessions dict
#
# get_call_session(self, call_id: str) -> CallSession or None
# - Returns CallSession for given call_id
# - Used by: Other components to access call state
#
# end_call_session(self, call_id: str) -> None
# - Removes CallSession from active_sessions
# - Logs final call statistics
# - Calculates call duration
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Must handle multiple simultaneous calls
# - Each call runs in separate thread
# - SIP server must remain stable
# - All errors must be caught and logged
# - Calls must end gracefully on timeout
#
# ERROR HANDLING:
# ---------------
# - SIP registration fails: Retry 3 times, then exit
# - Incoming call fails: Log error, continue serving
# - Audio playback fails: Log error, continue call flow
# - DTMF collection fails: Retry once, then use fallback
# - IVR flow crashes: End call gracefully, log error
#
# THREADING:
# ==========
# - SIP server runs in main thread
# - Each call runs in separate thread
# - Use threading.Thread for call threads
# - Use queue.Queue for thread-safe communication
# - Use threading.Event for signaling
#
# LOGGING:
# ========
# Log all call events:
# - "SIP server starting..."
# - "Account registered: {username}@{domain}"
# - "Incoming call from: {caller_id}"
# - "Call answered: {call_id}"
# - "Call ended: {call_id}, duration: {seconds}s"
# - "SIP server stopped"
#
# TESTING CHECKLIST:
# ==================
# □ PJSUA2 initializes without errors
# □ SIP account registers successfully
# □ Incoming calls are answered
# □ Audio can be played to caller
# □ DTMF digits are detected
# □ Voice recording works
# □ Call threads don't block server
# □ Multiple simultaneous calls work
# □ Server shuts down gracefully
# □ All errors logged correctly
#
# INTEGRATION:
# ============
# - main.py calls start() to begin server
# - ivr_flow.py receives call_session from process_call()
# - audio_player.py uses play_audio_to_caller()
# - dtmf_collector.py uses collect_dtmf_from_call()
# - voice_recorder.py uses record_from_caller()
#
# PJSUA2 DOCUMENTATION:
# =====================
# - Official docs: https://www.pjsip.org/docs.htm
# - Python bindings: Check pjsua2 module documentation
# - Examples: Look for PJSUA2 Python examples online
#
# IMPORTANT NOTES:
# ================
# - PJSUA2 is blocking - use threads for concurrent calls
# - Audio format must match (8kHz, mono, 16-bit)
# - SIP credentials must be correct (test with softphone first)
# - Firewall must allow SIP traffic (port 5060)
# - NAT traversal may require STUN server
