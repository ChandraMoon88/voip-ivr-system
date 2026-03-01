# EMERGENCY_CHECKER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles emergency condition detection:
# - Analyzing symptoms for emergency patterns
# - Keyword-based emergency detection
# - Rule-based emergency matching
# - Emergency transfer initiation
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: EMERGENCY CHECKER CLASS
# ----------------------------------
# Create a class called EmergencyChecker with:
#
# __init__(self, config)
# - Store config reference
# - Load emergency rules from data/emergency_rules.json
# - Copy emergency_rules.json from application/snomed_data/
# - Initialize emergency keyword patterns
# - Define emergency severity levels
#
# _load_emergency_rules(self) -> None
# - Loads emergency detection rules
# - Source: data/emergency_rules.json
# - Structure:
#   {
#     "rules": [
#       {
#         "rule_id": 1,
#         "name": "Cardiac Emergency",
#         "keywords": ["chest pain", "shortness of breath"],
#         "required_any": ["chest pain", "chest tightness"],
#         "required_with": ["shortness of breath", "sweating"],
#         "priority": "emergency",
#         "specialist_override": "Cardiologist"
#       }
#     ]
#   }
# - Store rules in list for processing
#
# SECTION 2: EMERGENCY DETECTION
# ------------------------------
# Implement:
#
# check_emergency(self, symptoms_text: str) -> dict
# - Main entry point for emergency check
# - Analyzes symptoms_text for emergency patterns
# - Returns dict:
#   {
#     "is_emergency": bool,
#     "rule_matched": str or None,
#     "priority": str or None,
#     "keywords_found": list,
#     "confidence": float,
#     "recommended_action": str
#   }
# - Used by: ivr_flow.py step 5
#
# _match_keywords(self, symptoms_text: str,
#                 keywords: list) -> list
# - Matches emergency keywords in text
# - Returns list of matched keywords
# - Case-insensitive matching
# - Used by: Rule evaluation
#
# SECTION 3: RULE EVALUATION
# --------------------------
# Implement:
#
# _evaluate_rule(self, rule: dict,
#                symptoms_text: str) -> dict
# - Evaluates a single emergency rule
# - Checks if rule conditions met
# - Returns dict:
#   {
#     "matched": bool,
#     "confidence": float,
#     "keywords_found": list
#   }
# - Used by: Rule processing
#
# _check_required_any(self, symptoms_text: str,
#                     required_terms: list) -> bool
# - Checks if ANY of required terms present
# - Returns True if at least one found
# - Used by: Rule condition evaluation
#
# _check_required_with(self, symptoms_text: str,
#                      required_terms: list) -> bool
# - Checks if ALL of required terms present
# - Returns True if all found
# - Used by: Rule condition evaluation
#
# SECTION 4: KEYWORD PATTERNS
# ---------------------------
# Implement:
#
# _load_emergency_keywords(self) -> None
# - Loads emergency keyword patterns
# - Categories:
#   - Cardiac: chest pain, shortness of breath, palpitations
#   - Neurological: severe headache, confusion, weakness
#   - Respiratory: difficulty breathing, choking
#   - Trauma: severe bleeding, fracture, burn
#   - Other: severe pain, unconscious, seizure
# - Store in categorized dict
#
# _match_keyword_pattern(self, text: str,
#                        pattern: str) -> bool
# - Matches keyword pattern in text
# - Supports wildcards and variations
# - Returns True if matched
#
# SECTION 5: SEVERITY CLASSIFICATION
# ----------------------------------
# Implement:
#
# _classify_severity(self, rule: dict) -> str
# - Classifies emergency severity
# - Levels:
#   - "critical": Immediate life-threatening
#   - "emergency": Urgent medical attention needed
#   - "urgent": Soon medical attention recommended
# - Returns severity level
#
# _get_recommended_action(self, severity: str) -> str
# - Gets recommended action for severity
# - "critical" → "Call 108 immediately"
# - "emergency" → "Transfer to emergency services"
# - "urgent" → "Recommend immediate doctor visit"
# - Returns action string
#
# SECTION 6: EMERGENCY RESPONSE
# -----------------------------
# Implement:
#
# handle_emergency(self, call_session: CallSession,
#                  emergency_result: dict) -> None
# - Handles detected emergency
# - Plays emergency prompt
# - "Your symptoms may indicate a medical emergency."
# - "Please call 108 for immediate assistance."
# - Initiates transfer to emergency services
# - Logs emergency detection
#
# _play_emergency_prompt(self, call_session: CallSession,
#                        language: str) -> None
# - Plays emergency warning prompt
# - Language-specific prompts
# - Uses audio_player from shreya
#
# _transfer_to_emergency(self, call_session: CallSession) -> None
# - Transfers call to emergency services
# - Uses call_handler transfer function
# - Emergency number: 108 (India)
#
# SECTION 7: LANGUAGE-SPECIFIC KEYWORDS
# -------------------------------------
# Implement:
#
# _get_keywords_for_language(self, language: str) -> dict
# - Gets emergency keywords for language
# - English: ["chest pain", "shortness of breath"]
# - Hindi: ["छाती दर्द", "सांस लेने में तकलीफ"]
# - Telugu: ["ఛాతీ నొప్పి", "శ్వాస తీసుకోవడంలో ఇబ్బంది"]
# - Returns keywords dict
#
# _translate_emergency_prompt(self, prompt: str,
#                             language: str) -> str
# - Translates emergency prompt to language
# - Uses language_loader translations
# - Returns translated prompt
#
# SECTION 8: FALSE POSITIVE REDUCTION
# -----------------------------------
# Implement:
#
# _reduce_false_positives(self, matches: list,
#                         symptoms_text: str) -> list
# - Reduces false positive matches
# - Checks context:
#   - "history of chest pain" → not current emergency
#   - "had chest pain yesterday" → not current
#   - "no chest pain" → negation, not emergency
# - Returns filtered matches
#
# _check_negation(self, keyword: str,
#                 text: str) -> bool
# - Checks if keyword is negated
# - "no chest pain" → negated
# - "without shortness of breath" → negated
# - Returns True if negated
#
# SECTION 9: EMERGENCY LOGGING
# ----------------------------
# Implement:
#
# _log_emergency_detection(self, symptoms_text: str,
#                          result: dict) -> None
# - Logs emergency detection event
# - Includes:
#   - symptoms_text (truncated)
#   - rule_matched
#   - keywords_found
#   - confidence
#   - action_taken
# - Used by: Audit trail
#
# get_emergency_statistics(self) -> dict
# - Returns emergency detection statistics
# - Includes:
#   - total_checks: int
#   - emergencies_detected: int
#   - by_severity: dict
#   - by_rule: dict
#   - false_positive_rate: float
# - Used by: System monitoring
#
# SECTION 10: BATCH EMERGENCY CHECK
# ---------------------------------
# Implement:
#
# check_emergency_batch(self, symptoms_list: list) -> list
# - Checks multiple symptom texts
# - Returns list of emergency results
# - Used by: Batch processing, testing
#
# check_emergency_with_confidence(self, symptoms_text: str) -> dict
# - Checks emergency with confidence score
# - Returns dict with confidence
# - Used by: Decision making
#
# SECTION 11: RULE MANAGEMENT
# ---------------------------
# Implement:
#
# add_emergency_rule(self, rule: dict) -> None
# - Adds new emergency rule
# - Validates rule structure
# - Adds to rules list
# - Used by: Dynamic rule updates
#
# remove_emergency_rule(self, rule_id: int) -> bool
# - Removes emergency rule by ID
# - Returns True if removed
# - Used by: Rule maintenance
#
# get_all_rules(self) -> list
# - Returns all emergency rules
# - Used by: Rule review, debugging
#
# SECTION 12: TESTING SUPPORT
# ---------------------------
# Implement:
#
# test_with_sample_symptoms(self) -> dict
# - Tests emergency detection with samples
# - Sample symptoms for each emergency type
# - Returns test results
# - Used by: Validation
#
# validate_rules(self) -> dict
# - Validates all emergency rules
# - Checks rule structure
# - Checks for conflicts
# - Returns validation report
# - Used by: Rule quality
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Emergency detection must be accurate
# - False positives must be minimized
# - Detection must complete within 200ms
# - All 3 languages must be supported
# - Emergency transfer must work reliably
#
# ERROR HANDLING:
# ---------------
# - Rules file missing: Log error, use defaults
# - Invalid rule structure: Skip rule, log warning
# - No matches: Return is_emergency=False
# - Transfer fails: Log error, play manual instructions
#
# PERFORMANCE:
# ============
# - Load rules on startup
# - Use efficient pattern matching
# - Short-circuit on first emergency match
# - Cache frequent symptom patterns
#
# LOGGING:
# ========
# Log all emergency events:
# - "Emergency check started"
# - "Emergency detected: {rule_name}"
# - "Keywords matched: {keywords}"
# - "Emergency transfer initiated"
# - "Emergency check completed: no emergency"
#
# TESTING CHECKLIST:
# ==================
# □ Emergency rules loaded correctly
# □ Keyword matching works
# □ Rule evaluation accurate
# □ Severity classification correct
# □ Emergency response works
# □ Transfer to emergency works
# □ Multi-language support works
# □ False positives minimized
# □ Statistics tracked
# □ All 15 emergency types covered
#
# INTEGRATION:
# ============
# - ivr_flow.py calls check_emergency()
# - text_cleaner.py output used as input
# - call_handler.py used for transfer
# - call_logger.py logs emergency events
#
# EMERGENCY RULES SOURCE:
# =======================
# Copy from application/snomed_data/emergency_rules.json
# Contains 15 emergency conditions:
# 1. Cardiac emergency
# 2. Stroke symptoms
# 3. Severe breathing difficulty
# 4. Severe bleeding
# 5. Severe trauma
# 6. Unconsciousness
# 7. Seizure
# 8. Severe burn
# 9. Poisoning
# 10. Severe allergic reaction
# 11. Suicidal thoughts
# 12. Severe abdominal pain
# 13. High fever with stiff neck
# 14. Sudden severe headache
# 15. Eye injury
#
# IMPORTANT NOTES:
# ================
# - Emergency detection is CRITICAL
# - Better false positive than false negative
# - Always err on side of caution
# - Test with real symptom descriptions
# - Update rules based on medical guidance
