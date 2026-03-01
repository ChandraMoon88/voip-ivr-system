# VOICE_RECORDER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles all voice recording functionality:
# - Recording caller's voice for symptom description
# - Silence detection for auto-stop
# - Audio format management
# - Recording quality validation
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: VOICE RECORDER CLASS
# -------------------------------
# Create a class called VoiceRecorder with:
#
# __init__(self, config, call_handler)
# - Store config reference
# - Store call_handler reference
# - Initialize PyAudio instance
# - Set recording parameters:
#   - FORMAT: pyaudio.paInt16 (16-bit)
#   - CHANNELS: 1 (mono)
#   - RATE: 8000 (8kHz telephone quality)
#   - CHUNK: 1024 (buffer size)
# - Define recording limits:
#   - MAX_DURATION: 15 seconds
#   - SILENCE_THRESHOLD: amplitude threshold
#   - SILENCE_DURATION: 2 seconds of silence to stop
#
# SECTION 2: BASIC RECORDING
# --------------------------
# Implement these methods:
#
# record_voice(self, call_session: CallSession, 
#              save_path: str, max_duration: int = 15) -> str or None
# - Main recording method
# - Opens audio stream from call
# - Records caller's voice
# - Stops on:
#   - max_duration reached
#   - silence detected
#   - caller hangs up
# - Saves to save_path as WAV
# - Returns path if successful, None on failure
# - Used by: Symptom collection
#
# _start_recording(self) -> None
# - Initializes recording buffer
# - Opens audio stream
# - Sets recording flag to True
# - Logs "Recording started"
#
# _stop_recording(self) -> None
# - Sets recording flag to False
# - Closes audio stream
# - Logs "Recording stopped"
#
# _save_recording(self, save_path: str) -> bool
# - Writes recorded audio to file
# - Creates directories if needed
# - Returns True if successful
#
# SECTION 3: SILENCE DETECTION
# ----------------------------
# Implement silence detection:
#
# _is_silence(self, audio_data: bytes, threshold: int) -> bool
# - Analyzes audio chunk for silence
# - Calculates RMS (Root Mean Square) amplitude
# - Returns True if below threshold
# - Used by: Auto-stop on silence
#
# _detect_silence_duration(self, silence_start: float) -> float
# - Calculates how long silence has lasted
# - Returns seconds of continuous silence
# - Used by: Silence timeout
#
# _handle_silence(self, silence_seconds: float) -> bool
# - Called when silence detected
# - Returns True if should stop recording
# - Stops if silence > SILENCE_DURATION
#
# SECTION 4: DURATION MANAGEMENT
# ------------------------------
# Implement duration tracking:
#
# _check_duration(self, start_time: float, max_duration: int) -> bool
# - Checks if max duration reached
# - Returns True if should stop
# - Logs "Max duration reached"
#
# _get_remaining_time(self, start_time: float, max_duration: int) -> int
# - Returns seconds remaining
# - Used by: Progress announcements
#
# SECTION 5: RECORDING QUALITY
# ----------------------------
# Implement quality validation:
#
# check_recording_quality(self, file_path: str) -> dict
# - Analyzes recorded audio quality
# - Returns dict with:
#   - duration: float (seconds)
#   - volume_avg: float (average volume)
#   - volume_max: float (peak volume)
#   - silence_ratio: float (0.0 to 1.0)
#   - is_usable: bool (True if good enough for STT)
# - Used by: Validating symptom recordings
#
# _is_recording_usable(self, quality: dict) -> bool
# - Determines if recording is usable for STT
# - Checks:
#   - Duration > 1 second
#   - Volume not too low
#   - Silence ratio < 0.8 (not mostly silence)
# - Returns True if usable
#
# warn_poor_quality(self, call_session: CallSession, 
#                   quality: dict) -> bool
# - Warns if quality is poor
# - Asks "Recording is quiet, try again?"
# - Returns True if user wants to retry
# - Used by: Quality assurance
#
# SECTION 6: AUDIO STREAM MANAGEMENT
# ----------------------------------
# Implement stream handling:
#
# _open_audio_stream(self, call: MyCall) -> bool
# - Opens audio stream from call
# - Configures for recording
# - Returns True if successful
#
# _read_audio_chunk(self, timeout_seconds: float) -> bytes or None
# - Reads chunk of audio data
# - Times out after timeout_seconds
# - Returns audio data or None
#
# _close_audio_stream(self) -> None
# - Closes audio stream
# - Releases resources
#
# SECTION 7: FILE MANAGEMENT
# --------------------------
# Implement file operations:
#
# _generate_filename(self, call_id: str) -> str
# - Generates unique filename
# - Format: "{call_id}_{timestamp}_symptom.wav"
# - Returns full path in temp/recordings/
#
# _ensure_directory_exists(self, directory: str) -> None
# - Creates directory if doesn't exist
# - Used by: temp/recordings/
#
# _cleanup_old_recordings(self, max_age_hours: int = 24) -> int
# - Deletes recordings older than max_age_hours
# - Returns count of deleted files
# - Used by: Disk space management
#
# SECTION 8: RECORDING MODES
# --------------------------
# Implement different recording modes:
#
# record_with_prompts(self, call_session: CallSession,
#                     save_path: str, prompt_intervals: list) -> str or None
# - Records with periodic prompts
# - Example: Every 5 seconds play "Continue describing..."
# - prompt_intervals: [5, 10] (seconds)
# - Returns path to recording
#
# record_until_keypress(self, call_session: CallSession,
#                       save_path: str, stop_key: str = "#") -> str or None
# - Records until caller presses a key
# - stop_key: key to stop recording
# - Returns path to recording
# - Used by: User-controlled recording
#
# record_fixed_duration(self, call_session: CallSession,
#                       save_path: str, duration: int) -> str or None
# - Records for fixed duration
# - No silence detection
# - Returns path to recording
# - Used by: Timed recordings
#
# SECTION 9: ERROR HANDLING
# -------------------------
# Implement error methods:
#
# _handle_recording_error(self, error: Exception) -> None
# - Logs recording error
# - Cleans up resources
# - Determines if retry is possible
#
# _handle_disk_full(self) -> None
# - Handles disk space error
# - Cleans up old recordings
# - Logs critical error
#
# _handle_audio_stream_error(self, error: Exception) -> None
# - Handles audio stream errors
# - Attempts stream recovery
# - Falls back to alternative method
#
# SECTION 10: ADVANCED FEATURES
# -----------------------------
# Implement advanced recording:
#
# record_with_noise_reduction(self, call_session: CallSession,
#                             save_path: str) -> str or None
# - Applies noise reduction during recording
# - Uses spectral subtraction or similar
# - Returns path to cleaned recording
# - Used by: Improving STT accuracy
#
# record_stereo(self, call_session: CallSession,
#               save_path: str) -> str or None
# - Records both caller and system prompts
# - Left channel: caller
# - Right channel: system prompts
# - Used by: Debugging, quality assurance
#
# get_recording_transcript(self, file_path: str) -> str or None
# - Sends recording to STT immediately
# - Returns transcript text
# - Used by: Quick feedback
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Recording must start within 500ms
# - Silence detection must be accurate
# - Audio format must be 8kHz, mono, 16-bit WAV
# - Recording must not distort audio
# - File must be saved atomically (not partial)
#
# ERROR HANDLING:
# ---------------
# - Audio stream fails: Retry once, then use fallback
# - Disk full: Clean up old files, log error
# - Recording too quiet: Warn user, offer retry
# - Call disconnected: Stop recording, save partial
# - Silence detection fails: Use duration limit
#
# PERFORMANCE:
# ============
# - Buffer audio in chunks (1024 samples)
# - Write to file incrementally (not all at end)
# - Use minimal CPU (recording runs during call)
# - Release resources promptly after use
#
# LOGGING:
# ========
# Log all recording events:
# - "Recording started: {save_path}"
# - "Silence detected: {seconds}s"
# - "Recording stopped: duration={seconds}s"
# - "Recording saved: {file_path}"
# - "Recording quality: {quality_summary}"
#
# TESTING CHECKLIST:
# ==================
# □ Basic recording works
# □ Silence detection stops recording
# □ Duration limit enforced
# □ Quality check accurate
# □ Poor quality warning works
# □ File saved in correct format
# □ Old recordings cleaned up
# □ Recording with prompts works
# □ Recording until keypress works
# □ Errors handled gracefully
#
# INTEGRATION:
# ============
# - ivr_flow.py calls record_voice() for symptoms
# - speech_to_text.py receives file_path from record_voice()
# - call_handler.py provides audio stream
# - config.py provides recording settings
#
# AUDIO FORMAT:
# =============
# Format: WAV (PCM uncompressed)
# Sample Rate: 8000 Hz
# Channels: 1 (mono)
# Bit Depth: 16-bit
# Codec: PCM_S16LE
# Endianness: Little-endian
#
# PYAUDIO SETUP:
# ==============
# Initialize with:
# - pyaudio.PyAudio()
# - format = pyaudio.paInt16
# - channels = 1
# - rate = 8000
# - frames_per_buffer = 1024
#
# SILENCE THRESHOLD:
# ==================
# - Typical threshold: 500 (16-bit amplitude)
# - Adjust based on line quality
# - Test with real phone calls
# - Silence duration: 2-3 seconds
#
# IMPORTANT NOTES:
# ================
# - Recording happens during active call
# - Audio comes from call's audio stream
# - Not from microphone (from SIP stream)
# - Test with actual phone line
# - Consider line noise and compression
# - Handle packet loss in SIP stream
