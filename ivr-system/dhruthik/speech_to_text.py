# SPEECH_TO_TEXT.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles all speech-to-text (STT) conversion:
# - Vosk offline STT (primary)
# - Google Cloud STT (fallback)
# - Multi-language support (Hindi, Telugu, English)
# - Audio preprocessing for better accuracy
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: STT ENGINE CLASS
# ---------------------------
# Create a class called SpeechToText with:
#
# __init__(self, config)
# - Store config reference
# - Initialize Vosk models for all 3 languages
# - Load models from data/vosk_models/
# - Set up Google Cloud STT credentials (if using fallback)
# - Define STT priority: Vosk first, Google fallback
#
# _load_vosk_models(self) -> None
# - Loads Vosk models for each language
# - Model paths from config:
#   - Hindi: data/vosk_models/vosk-model-hi-0.2.2
#   - Telugu: data/vosk_models/vosk-model-small-te-0.4
#   - English: data/vosk_models/vosk-model-small-en-us-0.15
# - Verify models exist, log error if missing
# - Store models in dict: {language: model}
#
# SECTION 2: PRIMARY STT (VOSK)
# -----------------------------
# Implement:
#
# transcribe_with_vosk(self, audio_file_path: str,
#                      language: str) -> str or None
# - Transcribes audio using Vosk
# - Opens audio file
# - Creates Vosk recognizer with model for language
# - Feeds audio data in chunks
# - Gets transcription result
# - Returns transcribed text or None on failure
# - Logs transcription result
# - Used by: Primary STT
#
# _process_vosk_result(self, result: str) -> str
# - Processes Vosk JSON result
# - Extracts text from JSON
# - Cleans up formatting
# - Returns clean text
#
# SECTION 3: FALLBACK STT (GOOGLE)
# --------------------------------
# Implement:
#
# transcribe_with_google(self, audio_file_path: str,
#                        language: str) -> str or None
# - Transcribes audio using Google Cloud STT
# - Loads audio file
# - Configures Google Cloud STT with language
# - Sends to Google API
# - Receives transcription
# - Returns transcribed text or None on failure
# - Requires: GOOGLE_APPLICATION_CREDENTIALS
# - Used by: Fallback when Vosk fails
#
# _check_google_credentials(self) -> bool
# - Checks if Google credentials are configured
# - Returns True if credentials file exists
# - Returns False if not configured
#
# SECTION 4: MAIN TRANSCRIPTION
# -----------------------------
# Implement:
#
# transcribe(self, audio_file_path: str,
#            language: str) -> str or None
# - Main entry point for STT
# - Tries Vosk first (primary)
# - If Vosk fails: Tries Google (fallback)
# - If both fail: Returns None
# - Logs which engine succeeded/failed
# - Returns transcribed text
# - Used by: ivr_flow.py symptom processing
#
# transcribe_with_retry(self, audio_file_path: str,
#                       language: str, max_retries: int = 2) -> str or None
# - Transcribes with retry logic
# - Retries failed STT up to max_retries times
# - Returns transcribed text or None
# - Used by: Critical transcriptions
#
# SECTION 5: AUDIO PREPROCESSING
# ------------------------------
# Implement preprocessing methods:
#
# _preprocess_audio(self, audio_file_path: str) -> str
# - Preprocesses audio for better STT accuracy
# - Steps:
#   1. Normalize volume
#   2. Reduce noise (if possible)
#   3. Ensure correct format (8kHz, mono, 16-bit)
#   4. Trim silence from ends
# - Saves preprocessed audio to temp file
# - Returns path to preprocessed file
#
# _remove_silence(self, audio_data: bytes,
#                 threshold: int) -> bytes
# - Removes silent portions from audio
# - Detects silence using amplitude threshold
# - Removes silence from start and end
# - Returns cleaned audio data
#
# _normalize_volume(self, audio_file_path: str) -> str
# - Normalizes audio volume
# - Uses pydub or similar
# - Prevents clipping
# - Returns path to normalized file
#
# SECTION 6: LANGUAGE-SPECIFIC STT
# --------------------------------
# Implement language handling:
#
# _get_vosk_model_for_language(self, language: str) -> VoskModel
# - Returns Vosk model for specified language
# - Maps language name to model:
#   - "hindi" -> Hindi model
#   - "telugu" -> Telugu model
#   - "english" -> English model
# - Returns model or None if not available
#
# _get_google_language_code(self, language: str) -> str
# - Converts language name to Google language code
# - "hindi" -> "hi-IN"
# - "telugu" -> "te-IN"
# - "english" -> "en-US"
# - Returns language code
#
# SECTION 7: TRANSCRIPTION QUALITY
# --------------------------------
# Implement quality assessment:
#
# _assess_transcription_quality(self, text: str,
#                               audio_file_path: str) -> dict
# - Assesses transcription quality
# - Returns dict with:
#   - word_count: int
#   - avg_word_length: float
#   - has_medical_terms: bool
#   - confidence: float (estimated)
#   - is_usable: bool
# - Used by: Deciding if re-recording needed
#
# _is_transcription_usable(self, text: str) -> bool
# - Checks if transcription is usable
# - Criteria:
#   - Not empty
#   - At least 3 words
#   - Contains recognizable words
# - Returns True if usable
#
# SECTION 8: MEDICAL TERM ENHANCEMENT
# -----------------------------------
# Implement medical term handling:
#
# _enhance_medical_terms(self, text: str) -> str
# - Enhances recognition of medical terms
# - Corrects common STT errors:
#   - "fever" not "feverr"
#   - "headache" not "head ache"
#   - "cardiology" not "cardio logy"
# - Uses medical dictionary
# - Returns corrected text
#
# _load_medical_dictionary(self) -> dict
# - Loads medical term corrections
# - Common misspellings → correct spelling
# - Returns dictionary dict
#
# SECTION 9: BATCH TRANSCRIPTION
# ------------------------------
# Implement batch processing:
#
# transcribe_batch(self, audio_file_paths: list,
#                  language: str) -> list
# - Transcribes multiple audio files
# - Returns list of transcriptions
# - Used by: Batch processing, testing
#
# transcribe_with_confidence(self, audio_file_path: str,
#                            language: str) -> dict
# - Transcribes with confidence score
# - Returns dict:
#   - text: str
#   - confidence: float
#   - engine: str (vosk/google)
#   - language: str
# - Used by: Quality assessment
#
# SECTION 10: ERROR HANDLING
# --------------------------
# Implement error methods:
#
# _handle_vosk_error(self, error: Exception,
#                    audio_file_path: str) -> None
# - Logs Vosk error
# - Cleans up resources
# - Returns None (trigger fallback)
#
# _handle_google_error(self, error: Exception,
#                      audio_file_path: str) -> None
# - Logs Google error
# - Checks credentials
# - Returns None (no more fallbacks)
#
# _handle_stt_error(self, error: Exception,
#                   context: str) -> None
# - Generic STT error handler
# - Logs error with context
# - Determines if retry possible
#
# SECTION 11: CACHE MANAGEMENT
# ----------------------------
# Implement caching:
#
# _cache_transcription(self, audio_hash: str,
#                      text: str) -> None
# - Caches transcription by audio hash
# - Prevents re-transcribing same audio
# - Used by: Retry optimization
#
# _get_cached_transcription(self, audio_hash: str) -> str or None
# - Retrieves cached transcription
# - Returns text if cached
# - Returns None if not cached
#
# SECTION 12: STT STATISTICS
# --------------------------
# Implement statistics:
#
# get_stt_statistics(self) -> dict
# - Returns STT usage statistics
# - Includes:
#   - total_transcriptions: int
#   - vosk_success: int
#   - google_success: int
#   - failures: int
#   - avg_confidence: float
#   - by_language: dict
# - Used by: System monitoring
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Vosk must work offline (no internet required)
# - Google fallback requires internet
# - All 3 languages must be supported
# - Transcription must complete within 5 seconds
# - Audio format must be 8kHz, mono, 16-bit WAV
#
# ERROR HANDLING:
# ---------------
# - Vosk model missing: Log error, use Google only
# - Google credentials missing: Log warning, Vosk only
# - Audio file corrupt: Log error, return None
# - Transcription empty: Log warning, return empty string
# - Both engines fail: Return None, log critical
#
# PERFORMANCE:
# ============
# - Load models on startup (not per-transcription)
# - Process audio in chunks (streaming)
# - Cache transcriptions for retry
# - Use threading for concurrent transcriptions
#
# LOGGING:
# ========
# Log all STT events:
# - "STT started: {audio_file}, language: {language}"
# - "Vosk transcription: {text[:50]}..."
# - "Vosk failed: {error}, trying Google"
# - "Google transcription: {text[:50]}..."
# - "STT completed: {duration}ms"
# - "STT failed: both engines failed"
#
# TESTING CHECKLIST:
# ==================
# □ Vosk Hindi transcription works
# □ Vosk Telugu transcription works
# □ Vosk English transcription works
# □ Google fallback works
# □ Audio preprocessing improves accuracy
# □ Medical term enhancement works
# □ Error handling graceful
# □ Cache prevents re-transcription
# □ Statistics tracked accurately
# □ All 3 languages supported
#
# INTEGRATION:
# ============
# - ivr_flow.py calls transcribe() for symptoms
# - text_cleaner.py receives transcribed text
# - config.py provides model paths
# - call_logger.py logs STT events
#
# VOSK MODEL DOWNLOAD:
# ====================
# Hindi: https://alphacephei.com/vosk/models/vosk-model-hi-0.2.2.zip
# Telugu: https://alphacephei.com/vosk/models/vosk-model-small-te-0.4.zip
# English: https://alphacephei.com/vosk/models/vosk-model-small-en-us-0.15.zip
#
# Extract to: data/vosk_models/
#
# GOOGLE CLOUD SETUP:
# ===================
# 1. Create Google Cloud project
# 2. Enable Speech-to-Text API
# 3. Create service account
# 4. Download JSON credentials
# 5. Set env var: GOOGLE_APPLICATION_CREDENTIALS=/path/to/credentials.json
#
# IMPORTANT NOTES:
# ================
# - Vosk is offline (preferred)
# - Google requires internet and API key
# - Audio format critical for accuracy
# - Medical terms may need post-processing
# - Test with real phone recordings
