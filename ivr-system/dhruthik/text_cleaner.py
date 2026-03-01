# TEXT_CLEANER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles all text cleaning and normalization:
# - Cleaning STT output errors
# - Normalizing medical terms
# - Detecting and removing negations
# - Synonym mapping (colloquial → medical)
# - Text preprocessing for symptom mapping
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: TEXT CLEANER CLASS
# -----------------------------
# Create a class called TextCleaner with:
#
# __init__(self, config, language_loader)
# - Store config reference
# - Store language_loader reference
# - Load synonym dictionaries from application/
# - Load negation patterns
# - Load medical term normalizations
# - Initialize cleaning pipelines
#
# _load_synonym_dictionaries(self) -> None
# - Loads synonym mappings from application/app.py
# - Copy symptom_synonyms dictionary from SymptomNormalizer
# - Examples:
#   - "throwing up" → "vomiting"
#   - "running nose" → "nasal discharge"
#   - "body pain" → "myalgia"
# - Store in dict: {colloquial: medical_term}
#
# SECTION 2: BASIC TEXT CLEANING
# ------------------------------
# Implement:
#
# clean_text(self, text: str, language: str) -> str
# - Main entry point for text cleaning
# - Applies cleaning pipeline:
#   1. Lowercase (for English)
#   2. Remove special characters
#   3. Remove extra whitespace
#   4. Fix common STT errors
#   5. Expand contractions
#   6. Normalize numbers
# - Returns cleaned text
# - Used by: All symptom processing
#
# _remove_special_characters(self, text: str) -> str
# - Removes non-alphanumeric characters
# - Keeps: letters, numbers, spaces
# - Removes: *, #, @, etc. (DTMF artifacts)
# - Returns cleaned text
#
# _normalize_whitespace(self, text: str) -> str
# - Normalizes whitespace
# - Multiple spaces → single space
# - Removes leading/trailing spaces
# - Returns cleaned text
#
# SECTION 3: STT ERROR CORRECTION
# -------------------------------
# Implement:
#
# _fix_stt_errors(self, text: str, language: str) -> str
# - Fixes common STT transcription errors
# - Uses fuzzy matching for corrections
# - Examples:
#   - "feverr" → "fever"
#   - "headacke" → "headache"
#   - "nausea" → "nausea" (correct)
# - Returns corrected text
#
# _load_stt_error_patterns(self) -> dict
# - Loads common STT error patterns
# - Pattern → correction
# - Language-specific patterns
# - Returns error patterns dict
#
# SECTION 4: SYNONYM NORMALIZATION
# --------------------------------
# Implement:
#
# _normalize_synonyms(self, text: str, language: str) -> str
# - Replaces colloquial terms with medical terms
# - Uses synonym dictionary
# - Examples:
#   - "I'm throwing up" → "I'm vomiting"
#   - "running nose" → "nasal discharge"
#   - "watering eyes" → "lachrymation"
# - Returns normalized text
#
# _get_synonym(self, word: str, language: str) -> str
# - Gets medical synonym for word
# - Returns original if no synonym
# - Used by: Synonym replacement
#
# SECTION 5: NEGATION DETECTION
# -----------------------------
# Implement:
#
# _detect_negations(self, text: str, language: str) -> str
# - Detects and removes negated symptoms
# - Negation patterns:
#   - "no pain" → remove "pain"
#   - "not having fever" → remove "fever"
#   - "without cough" → remove "cough"
# - Returns text with negated symptoms removed
#
# _load_negation_patterns(self) -> list
# - Loads negation patterns for all languages
# - English: ["no", "not", "without", "never"]
# - Hindi: ["नहीं", "बिना"]
# - Telugu: ["లేదు", "కాదు"]
# - Returns patterns list
#
# _remove_negated_symptoms(self, text: str,
#                          patterns: list) -> str
# - Removes symptoms that are negated
# - Pattern matching with context
# - Returns cleaned text
#
# SECTION 6: MEDICAL TERM NORMALIZATION
# -------------------------------------
# Implement:
#
# _normalize_medical_terms(self, text: str) -> str
# - Normalizes medical terminology
# - Standardizes variations:
#   - "BP" → "blood pressure"
#   - "HR" → "heart rate"
#   - "MI" → "heart attack"
# - Returns normalized text
#
# _expand_medical_abbreviations(self, text: str) -> str
# - Expands medical abbreviations
# - Common abbreviations:
#   - "BP" → "blood pressure"
#   - "Sugar" → "diabetes"
#   - "ECG" → "electrocardiogram"
# - Returns expanded text
#
# SECTION 7: LANGUAGE-SPECIFIC CLEANING
# -------------------------------------
# Implement:
#
# _clean_hindi_text(self, text: str) -> str
# - Hindi-specific cleaning
# - Devanagari script normalization
# - Hindi medical term mapping
# - Returns cleaned Hindi text
#
# _clean_telugu_text(self, text: str) -> str
# - Telugu-specific cleaning
# - Telugu script normalization
# - Telugu medical term mapping
# - Returns cleaned Telugu text
#
# _clean_english_text(self, text: str) -> str
# - English-specific cleaning
# - Standard English cleaning pipeline
# - Returns cleaned English text
#
# SECTION 8: SYMPTOM EXTRACTION
# -----------------------------
# Implement:
#
# extract_symptoms(self, text: str, language: str) -> list
# - Extracts individual symptoms from text
# - Returns list of symptom strings
# - Example:
#   - Input: "I have fever and cough"
#   - Output: ["fever", "cough"]
# - Used by: Symptom mapping
#
# _tokenize_symptoms(self, text: str) -> list
# - Tokenizes text into symptom tokens
# - Splits on conjunctions: "and", "or", ","
# - Returns symptom list
#
# SECTION 9: SYMPTOM VALIDATION
# -----------------------------
# Implement:
#
# _validate_symptoms(self, symptoms: list) -> list
# - Validates extracted symptoms
# - Removes invalid symptoms:
#   - Too short (< 3 chars)
#   - Not medical terms
#   - Garbage from STT
# - Returns valid symptoms list
#
# _is_valid_symptom(self, symptom: str) -> bool
# - Checks if symptom is valid
# - Checks against medical dictionary
# - Returns True if valid
#
# SECTION 10: TEXT ENRICHMENT
# ---------------------------
# Implement:
#
# _enrich_symptom_text(self, text: str) -> str
# - Enriches symptom text with context
# - Adds implicit information:
#   - "chest pain" → "chest pain, cardiac symptom"
#   - "headache" → "headache, neurological symptom"
# - Returns enriched text
# - Used by: Improving mapping accuracy
#
# SECTION 11: CLEANING STATISTICS
# -------------------------------
# Implement:
#
# get_cleaning_statistics(self) -> dict
# - Returns text cleaning statistics
# - Includes:
#   - total_texts_cleaned: int
#   - avg_length_before: float
#   - avg_length_after: float
#   - negations_removed: int
#   - synonyms_normalized: int
#   - stt_errors_fixed: int
# - Used by: Quality monitoring
#
# SECTION 12: BATCH CLEANING
# --------------------------
# Implement:
#
# clean_batch(self, texts: list, language: str) -> list
# - Cleans multiple texts
# - Returns list of cleaned texts
# - Used by: Batch processing
#
# clean_with_metadata(self, text: str, language: str) -> dict
# - Cleans text with metadata
# - Returns dict:
#   - cleaned_text: str
#   - original_length: int
#   - cleaned_length: int
#   - changes_made: list
#   - symptoms_extracted: list
# - Used by: Detailed analysis
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Cleaning must preserve meaning
# - Negations must be accurately detected
# - Medical terms must be normalized
# - All 3 languages must be supported
# - Processing must complete within 500ms
#
# ERROR HANDLING:
# ---------------
# - Empty text: Return empty string
# - Unknown language: Use English cleaning
# - Invalid UTF-8: Log error, return original
# - Dictionary missing: Use default patterns
#
# PERFORMANCE:
# ============
# - Load dictionaries on startup
# - Use compiled regex patterns
# - Cache frequent transformations
# - Process in memory (no disk I/O)
#
# DATA SOURCES:
# =============
# Copy from application/app.py SymptomNormalizer:
# - symptom_synonyms dictionary
# - NEGATION_PATTERNS
# - symptom_to_specialist_map (reference)
#
# LOGGING:
# ========
# Log cleaning events:
# - "Text cleaning started: {length} chars"
# - "STT errors fixed: {count}"
# - "Negations removed: {count}"
# - "Synonyms normalized: {count}"
# - "Text cleaning completed: {length} chars"
#
# TESTING CHECKLIST:
# ==================
# □ Basic text cleaning works
# □ STT error correction works
# □ Synonym normalization works
# □ Negation detection works
# □ Medical term normalization works
# □ Language-specific cleaning works
# □ Symptom extraction works
# □ Symptom validation works
# □ Text enrichment works
# □ Statistics tracked
#
# INTEGRATION:
# ============
# - speech_to_text.py output → clean_text()
# - emergency_checker.py uses cleaned text
# - keyword_matcher.py uses cleaned text
# - symptom_mapper.py uses extracted symptoms
#
# EXAMPLE TRANSFORMATIONS:
# ========================
# Input: "I have feever and I am throwing up"
# Output: "fever vomiting"
#
# Input: "no cough but running nose"
# Output: "nasal discharge" (cough removed due to negation)
#
# Input: "BP high aur chest pain"
# Output: "blood pressure chest pain"
#
# IMPORTANT NOTES:
# ================
# - Preserve symptom meaning during cleaning
# - Negation detection is critical (don't map "no pain" to pain)
# - Medical terms improve mapping accuracy
# - Test with real STT output (not just clean text)
# - Handle code-mixed text (Hindi + English)
