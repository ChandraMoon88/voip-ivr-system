# FALLBACK_HANDLER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles manual specialist selection fallback:
# - When automated mapping has low confidence
# - When patient wants to choose specialist
# - When all mapping methods fail
# - Patient-friendly specialist menu
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: FALLBACK HANDLER CLASS
# ---------------------------------
# Create a class called FallbackHandler with:
#
# __init__(self, config, language_loader)
# - Store config reference
# - Store language_loader reference (from shreya)
# - Define the 3 supported specialists:
#   - General Medicine
#   - Cardiology
#   - Orthopedics
# - Define specialist descriptions for each language
# - Define DTMF mappings for specialist selection
#
# _load_specialist_descriptions(self) -> None
# - Loads specialist descriptions for all languages
# - Structure:
#   {
#     "english": {
#       "General Medicine": "For fever, cold, cough, and general ailments",
#       "Cardiology": "For heart-related problems, chest pain, blood pressure",
#       "Orthopedics": "For bone, joint, and muscle problems"
#     },
#     "hindi": { ... },
#     "telugu": { ... }
#   }
# - Used by: Specialist menu prompts
#
# SECTION 2: SPECIALIST MENU
# --------------------------
# Implement:
#
# play_specialist_menu(self, call_session: CallSession) -> None
# - Plays specialist selection menu
# - Prompt structure:
#   "Please select a specialist:"
#   "Press 1 for General Medicine"
#   "Press 2 for Cardiology"
#   "Press 3 for Orthopedics"
# - Uses audio_player from shreya
# - Language-specific prompts
# - Used by: Manual specialist selection
#
# _play_specialist_description(self, call_session: CallSession,
#                              specialist: str) -> None
# - Plays description for a specialist
# - Example: "General Medicine - for fever, cold, cough, and general ailments"
# - Uses TTS for dynamic description
# - Used by: Patient information
#
# SECTION 3: SPECIALIST COLLECTION
# --------------------------------
# Implement:
#
# collect_specialist_selection(self, call_session: CallSession,
#                              timeout_seconds: int = 10) -> str or None
# - Collects specialist selection via DTMF
# - Maps keys to specialists:
#   - "1" → "General Medicine"
#   - "2" → "Cardiology"
#   - "3" → "Orthopedics"
# - Times out after timeout_seconds
# - Returns selected specialist or None
# - On invalid key: Play error, allow retry (max 3 times)
# - Used by: Manual specialist flow
#
# _validate_specialist_key(self, key: str) -> bool
# - Validates DTMF key for specialist
# - Valid keys: "1", "2", "3"
# - Returns True if valid
#
# _get_specialist_for_key(self, key: str) -> str or None
# - Maps DTMF key to specialist
# - Returns specialist name or None
#
# SECTION 4: CONFIRMATION
# -----------------------
# Implement:
#
# confirm_specialist_selection(self, call_session: CallSession,
#                              specialist: str) -> bool
# - Confirms specialist selection with patient
# - Plays: "You selected {specialist}. Is this correct?"
# - "Press 1 for Yes, Press 2 for No"
# - Returns True if confirmed, False otherwise
# - On No: Return to specialist menu
#
# _play_selection_confirmation(self, call_session: CallSession,
#                              specialist: str) -> None
# - Plays selection confirmation prompt
# - Uses TTS for specialist name
# - Used by: Confirmation flow
#
# SECTION 5: SPECIALIST INFORMATION
# ---------------------------------
# Implement:
#
# get_specialist_info(self, specialist: str,
#                     language: str) -> dict
# - Gets detailed information about specialist
# - Returns dict:
#   {
#     "name": str,
#     "description": str,
#     "common_symptoms": list,
#     "when_to_visit": str
#   }
# - Used by: Patient education
#
# _get_common_symptoms_for_specialist(self, specialist: str,
#                                     language: str) -> list
# - Gets common symptoms for specialist
# - Examples for Cardiology:
#   - Chest pain
#   - Shortness of breath
#   - Palpitations
#   - High blood pressure
# - Returns symptoms list
#
# SECTION 6: SPECIALIST COMPARISON
# --------------------------------
# Implement:
#
# compare_specialists(self, specialists: list,
#                     language: str) -> str
# - Compares multiple specialists
# - Returns comparison text:
#   "General Medicine is for general ailments like fever and cough.
#    Cardiology is for heart-related problems.
#    Orthopedics is for bone and joint problems."
# - Used by: Helping patient decide
#
# _generate_comparison_text(self, specialists: list,
#                           language: str) -> str
# - Generates comparison text
# - Highlights differences
# - Returns comparison string
#
# SECTION 7: RECOMMENDATION
# -------------------------
# Implement:
#
# recommend_specialist_for_symptoms(self, symptoms: list,
#                                   language: str) -> str or None
# - Recommends specialist based on symptoms
# - Simple keyword matching
# - Returns recommended specialist or None
# - Used by: Guided selection
#
# _match_symptoms_to_specialist(self, symptoms: list) -> dict
# - Matches symptoms to specialists
# - Simple scoring:
#   - Fever, cough → General Medicine
#   - Chest pain, palpitations → Cardiology
#   - Joint pain, bone pain → Orthopedics
# - Returns scores dict
#
# SECTION 8: ERROR HANDLING
# -------------------------
# Implement:
#
# _handle_invalid_selection(self, call_session: CallSession) -> None
# - Handles invalid specialist selection
# - Plays: "Invalid option. Please press 1, 2, or 3"
# - Increments retry counter
# - Used by: Input validation
#
# _handle_timeout_selection(self, call_session: CallSession) -> str
# - Handles timeout during specialist selection
# - Returns default specialist: "General Medicine"
# - Plays: "No selection made. Defaulting to General Medicine"
# - Used by: Timeout handling
#
# _handle_max_retries_exceeded(self, call_session: CallSession) -> str
# - Handles max retries exceeded
# - Returns default specialist
# - Plays: "Unable to process selection. Defaulting to General Medicine"
# - Used by: Error recovery
#
# SECTION 9: LANGUAGE SUPPORT
# ---------------------------
# Implement:
#
# _get_menu_prompt_for_language(self, language: str) -> str
# - Gets specialist menu prompt for language
# - Returns prompt text
# - Language-specific wording
#
# _translate_specialist_name(self, specialist: str,
#                            target_language: str) -> str
# - Translates specialist name to target language
# - Examples:
#   - "Cardiology" → "कार्डियोलॉजी" (Hindi)
#   - "Cardiology" → "హృదయ శాస్త్రం" (Telugu)
# - Returns translated name
#
# SECTION 10: STATISTICS
# ----------------------
# Implement:
#
# get_fallback_statistics(self) -> dict
# - Returns fallback usage statistics
# - Includes:
#   - total_fallbacks: int
#   - by_specialist: dict
#   - avg_selection_time: float
#   - confirmation_rate: float
#   - timeout_rate: float
# - Used by: System monitoring
#
# log_fallback_event(self, call_session: CallSession,
#                    event_type: str, details: dict) -> None
# - Logs fallback event
# - event_type:
#   - "menu_played"
#   - "specialist_selected"
#   - "confirmed"
#   - "timeout"
#   - "invalid_selection"
# - Used by: Audit trail
#
# SECTION 11: ADVANCED FEATURES
# -----------------------------
# Implement:
#
# play_specialist_comparison_menu(self, call_session: CallSession) -> str or None
# - Plays detailed comparison menu
# - "Press 1 to hear about General Medicine"
# - "Press 2 to hear about Cardiology"
# - "Press 3 to hear about Orthopedics"
# - "Press 0 to select specialist"
# - Returns selected specialist or None
# - Used by: Informed selection
#
# collect_specialist_with_retry(self, call_session: CallSession,
#                               max_retries: int = 3) -> str or None
# - Collects specialist with retry logic
# - Retries on invalid input
# - Returns selected specialist or None
# - Used by: Robust collection
#
# SECTION 12: TESTING SUPPORT
# ---------------------------
# Implement:
#
# test_specialist_menu(self) -> dict
# - Tests specialist menu flow
# - Simulates DTMF inputs
# - Returns test results
# - Used by: Validation
#
# validate_specialist_mappings(self) -> bool
# - Validates specialist DTMF mappings
# - Checks all keys map correctly
# - Returns True if valid
# - Used by: Configuration check
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Menu must be clear and concise
# - DTMF mapping must be consistent
# - Confirmation must work reliably
# - Timeout must use sensible default
# - All 3 languages must be supported
#
# ERROR HANDLING:
# ---------------
# - Invalid key: Play error, allow retry
# - Timeout: Use default (General Medicine)
# - Max retries: Use default, log warning
# - Audio playback fails: Use TTS fallback
#
# PERFORMANCE:
# ============
# - Menu prompt should be < 30 seconds
# - Selection timeout: 10 seconds
# - Max retries: 3
# - Total fallback time: < 2 minutes
#
# LOGGING:
# ========
# Log all fallback events:
# - "Fallback handler started"
# - "Specialist menu played"
# - "Specialist selected: {specialist}"
# - "Selection confirmed"
# - "Fallback completed"
#
# TESTING CHECKLIST:
# ==================
# □ Specialist menu plays correctly
# □ DTMF mapping works
# □ Invalid input handled
# □ Timeout handled
# □ Confirmation works
# □ Specialist descriptions accurate
# □ Multi-language support works
# □ Statistics tracked
# □ Error handling graceful
# □ Default specialist sensible
#
# INTEGRATION:
# ============
# - ivr_flow.py calls collect_specialist_selection()
# - symptom_mapper.py triggers fallback on low confidence
# - language_loader.py provides translations
# - audio_player.py plays prompts
# - call_logger.py logs fallback events
#
# SPECIALIST MAPPINGS:
# ====================
# DTMF Key → Specialist → Description
#
# 1 → General Medicine → "For fever, cold, cough, and general ailments"
# 2 → Cardiology → "For heart-related problems, chest pain, blood pressure"
# 3 → Orthopedics → "For bone, joint, and muscle problems"
#
# DEFAULT: General Medicine (safest option)
#
# MENU PROMPT EXAMPLE:
# ====================
# "Please select a specialist:
#  Press 1 for General Medicine - for fever, cold, cough, and general ailments.
#  Press 2 for Cardiology - for heart-related problems, chest pain, and blood pressure.
#  Press 3 for Orthopedics - for bone, joint, and muscle problems.
#  You have 10 seconds."
#
# IMPORTANT NOTES:
# ================
# - Fallback is PATIENT-FRIENDLY
# - Clear descriptions help patient choose
# - Confirmation prevents errors
# - Default is safe option (General Medicine)
# - Test with real users for clarity
