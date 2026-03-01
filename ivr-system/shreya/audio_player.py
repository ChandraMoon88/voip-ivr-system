# AUDIO_PLAYER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles all audio playback functionality including:
# - Playing pre-recorded audio prompts
# - Dynamic text-to-speech generation
# - Speaking numbers, digits, and times
# - Audio format conversion if needed
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: AUDIO PLAYER CLASS
# -----------------------------
# Create a class called AudioPlayer with:
#
# __init__(self, config, language_loader)
# - Store config reference
# - Store language_loader reference
# - Initialize pyaudio instance
# - Load digit audio files (0-9) for all languages
# - Set up audio stream for playback
#
# _load_digit_audio(self) -> None
# - Load WAV files for digits 0-9 in all languages
# - Store in dictionary:
#   {
#     "hindi": {0: path, 1: path, ...},
#     "telugu": {0: path, 1: path, ...},
#     "english": {0: path, 1: path, ...}
#   }
# - Verify all files exist, log warnings if missing
#
# SECTION 2: PRE-RECORDED AUDIO PLAYBACK
# --------------------------------------
# Implement these methods:
#
# play_prompt(self, call_session: CallSession, prompt_name: str) -> bool
# - Plays a pre-recorded audio prompt
# - Gets audio path from language_loader using prompt_name
# - Falls back to English if language audio missing
# - Returns True if successful, False on failure
# - Used by: All IVR menu prompts
#
# play_audio_file(self, call_session: CallSession, file_path: str) -> bool
# - Plays a specific audio file by path
# - Opens WAV file
# - Reads audio data
# - Streams to call's audio port
# - Waits for completion
# - Returns True if successful, False on failure
# - Used by: Custom audio playback
#
# play_audio_with_timeout(self, call_session: CallSession, file_path: str, 
#                         timeout_seconds: int) -> bool
# - Plays audio with maximum duration
# - Stops playback after timeout
# - Used by: Preventing hung playback
#
# SECTION 3: TEXT-TO-SPEECH
# -------------------------
# Implement dynamic TTS methods:
#
# speak_text(self, call_session: CallSession, text: str) -> bool
# - Converts text to speech using gTTS or pyttsx3
# - Saves to temporary file
# - Plays the temporary file
# - Deletes temporary file
# - Returns True if successful, False on failure
# - Used by: Speaking dynamic content
#
# _generate_tts_audio(self, text: str, language: str) -> str or None
# - Generates TTS audio file
# - Uses gTTS (Google Text-to-Speech) preferred
# - Falls back to pyttsx3 (offline) if gTTS fails
# - Saves to temp/tts/{timestamp}_{lang}.wav
# - Returns path to generated file, None on failure
#
# SECTION 4: DIGIT SPEAKING
# -------------------------
# Implement digit playback methods:
#
# play_digit(self, call_session: CallSession, digit: int) -> bool
# - Plays audio for single digit (0-9)
# - Gets digit audio from loaded files
# - Uses selected_language from call_session
# - Returns True if successful, False on failure
# - Used by: Speaking individual digits
#
# play_digits_sequence(self, call_session: CallSession, digits: str) -> bool
# - Plays a sequence of digits
# - Example: "123" plays "one", "two", "three"
# - Adds small pause between digits (100ms)
# - Returns True if successful, False on failure
# - Used by: Speaking phone numbers, IDs
#
# play_mobile_number(self, call_session: CallSession, mobile: str) -> bool
# - Plays mobile number with natural pacing
# - Groups digits: "9876543210" -> "98 765 43 210"
# - Adds pauses between groups
# - Returns True if successful, False on failure
# - Used by: Confirming mobile numbers
#
# SECTION 5: NUMBER SPEAKING
# --------------------------
# Implement number-to-word methods:
#
# play_number(self, call_session: CallSession, number: int) -> bool
# - Plays number as word in selected language
# - Example: 5 -> "five" (English)
# - Example: 5 -> "पाँच" (Hindi)
# - Example: 5 -> "ఐదు" (Telugu)
# - Uses language_loader.get_number_word()
# - Returns True if successful, False on failure
# - Used by: Speaking ages, counts
#
# play_time(self, call_session: CallSession, time_str: str) -> bool
# - Plays time in spoken form
# - Example: "09:00" -> "nine AM"
# - Example: "09:00" (Hindi) -> "सुबह नौ बजे"
# - Handles 24-hour format
# - Returns True if successful, False on failure
# - Used by: Speaking appointment times
#
# play_date(self, call_session: CallSession, date_str: str) -> bool
# - Plays date in spoken form
# - Example: "2026-03-01" -> "March first, twenty twenty-six"
# - Example: "2026-03-01" (Hindi) -> "एक मार्च, इक्कीस छत्तीस"
# - Returns True if successful, False on failure
# - Used by: Speaking appointment dates
#
# SECTION 6: APPOINTMENT ID SPEAKING
# ----------------------------------
# Implement appointment ID playback:
#
# play_appointment_id(self, call_session: CallSession, 
#                     appointment_id: str) -> bool
# - Plays appointment ID with proper formatting
# - Example: "APT00001" -> "A P T zero zero zero zero one"
# - Spells out letters, speaks digits
# - Returns True if successful, False on failure
# - Used by: Confirming appointments
#
# play_doctor_id(self, call_session: CallSession, doctor_id: str) -> bool
# - Plays doctor ID
# - Example: "D00123" -> "D zero zero one two three"
# - Returns True if successful, False on failure
# - Used by: Confirming doctor selection
#
# SECTION 7: AUDIO FORMAT HANDLING
# --------------------------------
# Implement format conversion methods:
#
# _convert_audio_format(self, input_path: str, output_path: str) -> bool
# - Converts audio to telephone format
# - Target: 8000 Hz, mono, 16-bit WAV
# - Uses pydub for conversion
# - Returns True if successful, False on failure
# - Used by: Ensuring compatibility
#
# _check_audio_format(self, file_path: str) -> dict
# - Analyzes audio file format
# - Returns: {sample_rate, channels, bits, duration}
# - Returns None if file invalid
# - Used by: Validating audio files
#
# SECTION 8: VOLUME CONTROL
# -------------------------
# Implement volume methods:
#
# set_playback_volume(self, volume: float) -> None
# - Sets playback volume (0.0 to 1.0)
# - Default: 0.8 (80%)
# - Used by: Adjusting for line quality
#
# normalize_audio_volume(self, file_path: str) -> bool
# - Normalizes audio file volume
# - Uses pydub normalize()
# - Saves back to same file
# - Returns True if successful, False on failure
# - Used by: Ensuring consistent volume
#
# SECTION 9: AUDIO QUEUE MANAGEMENT
# ---------------------------------
# Implement queue for sequential playback:
#
# queue_audio(self, call_session: CallSession, file_path: str) -> None
# - Adds audio file to playback queue
# - Queue ensures sequential playback
# - Used by: Playing multiple prompts in order
#
# play_queued_audio(self, call_session: CallSession) -> bool
# - Plays all queued audio files
# - Clears queue after playback
# - Returns True if all successful, False if any failed
# - Used by: Batch audio playback
#
# clear_queue(self, call_session: CallSession) -> None
# - Clears audio queue without playing
# - Used by: Canceling queued prompts
#
# SECTION 10: ERROR RECOVERY
# --------------------------
# Implement error handling:
#
# _handle_playback_error(self, error: Exception, file_path: str) -> None
# - Logs playback error with details
# - Attempts retry (up to 2 times)
# - Falls back to TTS if pre-recorded fails
# - Used by: Graceful error recovery
#
# _retry_playback(self, file_path: str, max_retries: int) -> bool
# - Retries failed playback
# - Waits 500ms between retries
# - Returns True if eventually successful
# - Used by: Handling transient errors
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - All audio must play at 8kHz, mono, 16-bit
# - Playback must not block call processing
# - TTS must work offline (pyttsx3 fallback)
# - Digits must play with consistent volume
# - Queue must maintain order
#
# ERROR HANDLING:
# ---------------
# - Audio file missing: Log error, use fallback
# - TTS generation fails: Log error, skip message
# - Playback fails: Retry twice, then continue
# - Format mismatch: Convert automatically
# - Volume too low: Normalize and retry
#
# PERFORMANCE:
# ============
# - Pre-load digit audio on startup
# - Cache TTS audio for repeated phrases
# - Use streaming for large audio files
# - Release audio resources promptly
#
# LOGGING:
# ========
# Log all audio events:
# - "Playing prompt: {prompt_name} ({language})"
# - "TTS generated: '{text[:30]}...'"
# - "Playback failed: {file_path}, error: {message}"
# - "Audio queued: {count} files"
#
# TESTING CHECKLIST:
# ==================
# □ Pre-recorded prompts play correctly
# □ TTS generates clear audio
# □ Digits play in correct language
# □ Numbers convert to words correctly
# □ Times speak naturally
# □ Appointment IDs speak clearly
# □ Audio format conversion works
# □ Volume normalization works
# □ Queue maintains order
# □ Errors handled gracefully
#
# INTEGRATION:
# ============
# - call_handler.py uses play_audio_file()
# - ivr_flow.py uses play_prompt()
# - booking_engine.py uses play_digits_sequence()
# - All components use speak_text() for dynamic content
#
# AUDIO FILE REQUIREMENTS:
# ========================
# Format: WAV (PCM uncompressed)
# Sample Rate: 8000 Hz
# Channels: 1 (mono)
# Bit Depth: 16-bit
# Codec: PCM_S16LE
#
# TTS LIBRARIES:
# ==============
# Primary: gTTS (Google Text-to-Speech)
# - Requires internet connection
# - High quality, natural sounding
# - Supports Hindi, Telugu, English
#
# Fallback: pyttsx3 (offline)
# - Works without internet
# - Lower quality but reliable
# - System-dependent voices
#
# IMPORTANT NOTES:
# ================
# - Always close audio streams after use
# - Delete temporary TTS files after playback
# - Handle audio format mismatches gracefully
# - Test with actual phone line (not just speakers)
# - Consider line noise and quality issues
