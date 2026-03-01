# LANGUAGE_LOADER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file manages all language-related functionality including:
# - Loading language-specific audio file mappings
# - Managing translations for dynamic text
# - Providing language-aware audio playback
# - Handling multi-language audio prompts
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: LANGUAGE MAPPING
# ---------------------------
# Create a class called LanguageLoader with:
#
# __init__(self, config)
# - Store config reference
# - Define supported languages: ["hindi", "telugu", "english"]
# - Define language codes: {"hindi": "hi", "telugu": "te", "english": "en"}
# - Define language names in native script:
#   - Hindi: "हिन्दी"
#   - Telugu: "తెలుగు"
#   - English: "English"
# - Call load_audio_mappings()
#
# load_audio_mappings(self) -> None
# - Load mapping of audio files for each language
# - Structure:
#   {
#     "hindi": {
#       "welcome": "audio_prompts/hindi/welcome.wav",
#       "language_menu": "audio_prompts/hindi/language_menu.wav",
#       ... (all other prompts)
#     },
#     "telugu": { ... },
#     "english": { ... }
#   }
# - Verify each file exists, log warning if missing
#
# SECTION 2: AUDIO FILE RETRIEVAL
# -------------------------------
# Implement these methods:
#
# get_audio_path(self, prompt_name: str, language: str) -> str or None
# - Returns full path to audio file for given prompt and language
# - Example: get_audio_path("welcome", "hindi")
# - Returns None if file doesn't exist
# - Falls back to English if language file missing
#
# get_all_prompts_for_language(self, language: str) -> dict
# - Returns all available prompts for a language
# - Returns dict: {"welcome": path, "language_menu": path, ...}
# - Used by: Audio player to verify availability
#
# check_audio_files_exist(self, language: str) -> list
# - Returns list of missing audio files for a language
# - Empty list means all files present
# - Used by: Startup validation
#
# SECTION 3: LANGUAGE DETECTION (DTMF-BASED)
# ------------------------------------------
# Implement these methods:
#
# get_language_from_dtmf(self, key: str) -> str or None
# - Maps DTMF key to language
# - "1" -> "hindi"
# - "2" -> "telugu"
# - "3" -> "english"
# - Returns None for invalid key
#
# get_dtmf_for_language(self, language: str) -> str or None
# - Maps language to DTMF key
# - "hindi" -> "1"
# - "telugu" -> "2"
# - "english" -> "3"
# - Returns None for unknown language
#
# SECTION 4: TRANSLATION SUPPORT (OPTIONAL)
# -----------------------------------------
# Implement these methods for dynamic text:
#
# translate_text(self, text: str, target_language: str) -> str
# - Translates English text to target language
# - Use application/app.py MedicalTranslator class as reference
# - Can use:
#   - Google Translate API (requires API key)
#   - MyMemory Translator (free, limited)
#   - Pre-defined translations dictionary
# - Returns translated text
# - For IVR, prefer pre-recorded audio over translation
#
# get_number_word(self, number: int, language: str) -> str
# - Returns word for a number in target language
# - Example: get_number_word(5, "hindi") -> "पाँच"
# - Example: get_number_word(5, "telugu") -> "ఐదు"
# - Example: get_number_word(5, "english") -> "five"
# - Support numbers 0-99 for time slots, dates, etc.
#
# get_time_word(self, time_str: str, language: str) -> str
# - Returns spoken form of time in target language
# - Example: get_time_word("09:00", "hindi") -> "सुबह नौ बजे"
# - Example: get_time_word("09:00", "telugu") -> "ఉదయం తొమ్మిది గంటలకు"
# - Example: get_time_word("09:00", "english") -> "nine AM"
# - Used for speaking appointment times
#
# SECTION 5: SPECIALIST NAMES IN LANGUAGES
# ----------------------------------------
# Implement these methods:
#
# get_specialist_name(self, specialist: str, language: str) -> str
# - Returns specialist name in target language
# - Example: get_specialist_name("Cardiology", "hindi") -> "कार्डियोलॉजी"
# - Example: get_specialist_name("Cardiology", "telugu") -> "హృదయ శాస్త్రం"
# - Example: get_specialist_name("Cardiology", "english") -> "Cardiology"
# - Use pre-defined translations for the 3 specialists:
#   - General Medicine
#   - Cardiology
#   - Orthopedics
#
# get_specialist_description(self, specialist: str, language: str) -> str
# - Returns description of what specialist treats
# - Example: "Cardiology" in Hindi:
#   "दिल की समस्याओं के लिए - छाती दर्द, हृदय रोग, ब्लड प्रेशर"
# - Used when patient asks for specialist info
#
# SECTION 6: GENDER-AWARE TRANSLATION
# -----------------------------------
# Implement these methods:
#
# get_gender_appropriate_text(self, text_male: str, text_female: str, 
#                              gender: str, language: str) -> str
# - Returns gender-appropriate text for some languages
# - Hindi has gendered speech
# - Example: "Your appointment" (Hindi male) vs (Hindi female)
# - English and Telugu less gendered
# - Returns appropriate text based on patient gender
#
# SECTION 7: AUDIO PROMPT STRUCTURE
# ---------------------------------
# Define the complete list of required audio prompts:
#
# REQUIRED_PROMPTS = [
#     "welcome",
#     "language_menu",
#     "existing_new_patient",
#     "enter_mobile_number",
#     "register_name",
#     "describe_symptoms",
#     "emergency_detected",
#     "specialist_confirmation",
#     "specialist_selection_menu",
#     "general_medicine",
#     "cardiology",
#     "orthopedics",
#     "booking_started",
#     "select_doctor",
#     "select_date",
#     "select_shift",
#     "select_time_slot",
#     "select_visit_type",
#     "confirm_booking",
#     "booking_confirmed",
#     "appointment_id",
#     "thank_you",
#     "error",
#     "invalid_option",
#     "please_try_again",
#     "transferring_call"
# ]
#
# Load this list in __init__ and verify all exist for all languages
#
# SECTION 8: FALLBACK BEHAVIOR
# ----------------------------
# Implement fallback logic:
#
# get_fallback_audio_path(self, prompt_name: str) -> str
# - Returns English audio path as fallback
# - Used when Hindi/Telugu audio missing
# - Ensures call can continue even if translation missing
#
# log_missing_audio(self, language: str, prompt_name: str) -> None
# - Logs warning when audio file missing
# - Includes language and prompt name
# - Helps identify gaps in audio coverage
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - All audio paths must be absolute
# - All prompts must exist for all 3 languages
# - Fallback to English must work seamlessly
# - Number/word translations must be accurate
# - Specialist names must be consistent across system
#
# ERROR HANDLING:
# ---------------
# - Missing audio file: Log warning, return fallback
# - Unknown language: Return English, log error
# - Translation failure: Return original English, log warning
# - Invalid number: Return "unknown" or English equivalent
#
# DATA STRUCTURES:
# ================
# Store translations in dictionaries:
#
# SPECIALIST_TRANSLATIONS = {
#     "hindi": {
#         "General Medicine": "सामान्य चिकित्सा",
#         "Cardiology": "कार्डियोलॉजी",
#         "Orthopedics": "ऑर्थोपेडिक्स"
#     },
#     "telugu": {
#         "General Medicine": "సాధారణ వైద్యం",
#         "Cardiology": "హృదయ శాస్త్రం",
#         "Orthopedics": "ఆర్థోపెడిక్స్"
#     },
#     "english": {
#         "General Medicine": "General Medicine",
#         "Cardiology": "Cardiology",
#         "Orthopedics": "Orthopedics"
#     }
# }
#
# NUMBER_WORDS = {
#     "hindi": {
#         0: "शून्य",
#         1: "एक",
#         2: "दो",
#         ... (up to 99)
#     },
#     "telugu": { ... },
#     "english": { ... }
# }
#
# TESTING CHECKLIST:
# ==================
# □ All audio paths resolve correctly
# □ Missing files detected and logged
# □ DTMF to language mapping works
# □ Language to DTMF mapping works
# □ Number words correct in all languages
# □ Specialist names consistent
# □ Fallback to English works
# □ All 26 prompts defined for all languages
#
# INTEGRATION:
# ============
# - audio_player.py imports get_audio_path()
# - ivr_flow.py imports get_language_from_dtmf()
# - booking_engine.py imports get_number_word()
# - All components use language codes from this file
#
# AUDIO FILE NAMING CONVENTION:
# =============================
# - Use lowercase with underscores: welcome.wav, language_menu.wav
# - Be descriptive: select_time_slot.wav (not select.wav)
# - Include context: specialist_confirmation.wav (not confirm.wav)
# - Consistent across all languages
#
# PERFORMANCE:
# ============
# - Load all mappings on startup (not on-demand)
# - Cache translations after first lookup
# - Pre-verify all audio files exist
# - Minimize disk I/O during calls
