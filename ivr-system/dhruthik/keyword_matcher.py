# KEYWORD_MATCHER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles keyword-based specialist matching:
# - Matching symptoms to specialists using keywords
# - Scoring specialists based on keyword matches
# - Using medical_keywords_clean.json mappings
# - Fast, reliable first-pass matching
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: KEYWORD MATCHER CLASS
# --------------------------------
# Create a class called KeywordMatcher with:
#
# __init__(self, config)
# - Store config reference
# - Load keyword mappings from data/medical_keywords_clean.json
# - Copy from application/medical_keywords_clean.json
# - Filter to only 3 specialists:
#   - General Medicine
#   - Cardiology
#   - Orthopedics
# - Build reverse index: specialist → keywords
# - Initialize scoring weights
#
# _load_keyword_mappings(self) -> None
# - Loads keyword to specialist mappings
# - Source: data/medical_keywords_clean.json
# - Structure:
#   {
#     "fever": "General Medicine",
#     "chest pain": "Cardiology",
#     "knee pain": "Orthopedics",
#     ... (167K+ entries, filter to relevant)
#   }
# - Store in dict for fast lookup
#
# _build_specialist_index(self) -> None
# - Builds reverse index: specialist → keywords
# - Structure:
#   {
#     "General Medicine": ["fever", "cold", "cough", ...],
#     "Cardiology": ["chest pain", "palpitations", ...],
#     "Orthopedics": ["joint pain", "bone pain", ...]
#   }
# - Used by: Specialist scoring
#
# SECTION 2: KEYWORD MATCHING
# ---------------------------
# Implement:
#
# match_keywords(self, symptoms_text: str) -> dict
# - Main entry point for keyword matching
# - Extracts keywords from symptoms_text
# - Maps keywords to specialists
# - Returns dict:
#   {
#     "matched_keywords": list,
#     "specialist_scores": dict,
#     "top_specialist": str,
#     "confidence": float
#   }
# - Used by: symptom_mapper.py
#
# _extract_keywords(self, symptoms_text: str) -> list
# - Extracts keywords from symptom text
# - Tokenizes text
# - Matches against keyword dictionary
# - Returns list of matched keywords
#
# SECTION 3: SPECIALIST SCORING
# -----------------------------
# Implement:
#
# _score_specialists(self, keywords: list) -> dict
# - Scores each specialist based on keywords
# - Scoring algorithm:
#   - Each keyword match: +1 point
#   - Multiple matches: cumulative
#   - Weighted by keyword specificity
# - Returns dict:
#   {
#     "General Medicine": 5,
#     "Cardiology": 3,
#     "Orthopedics": 2
#   }
#
# _calculate_confidence(self, scores: dict) -> float
# - Calculates confidence score
# - Based on:
#   - Score difference between top 2
#   - Total matches
#   - Coverage percentage
# - Returns confidence 0.0 to 1.0
#
# SECTION 4: FUZZY MATCHING
# -------------------------
# Implement:
#
# _fuzzy_match_keyword(self, word: str,
#                      keywords: list) -> str or None
# - Fuzzy matches word to known keywords
# - Uses fuzzywuzzy or rapidfuzz
# - Threshold: 80% similarity
# - Returns matched keyword or None
# - Handles STT errors and variations
#
# _calculate_similarity(self, word1: str,
#                       word2: str) -> float
# - Calculates string similarity
# - Uses Levenshtein distance
# - Returns similarity 0.0 to 1.0
#
# SECTION 5: KEYWORD VARIATIONS
# -----------------------------
# Implement:
#
# _get_keyword_variations(self, keyword: str) -> list
# - Gets variations of a keyword
# - Examples:
#   - "headache" → ["headache", "head pain", "head-ache"]
#   - "fever" → ["fever", "fevers", "feverish"]
# - Returns variations list
# - Used by: Improving match rate
#
# _normalize_keyword(self, keyword: str) -> str
# - Normalizes keyword to canonical form
# - Examples:
#   - "headaches" → "headache"
#   - "feverish" → "fever"
# - Returns canonical keyword
#
# SECTION 6: MULTI-WORD KEYWORDS
# ------------------------------
# Implement:
#
# _match_multi_word_keywords(self, text: str) -> list
# - Matches multi-word keywords
# - Examples:
#   - "chest pain" (2 words)
#   - "shortness of breath" (4 words)
# - Returns list of matched multi-word keywords
# - Priority over single-word matches
#
# _extract_ngrams(self, text: str, n: int) -> list
# - Extracts n-grams from text
# - n=2: bigrams
# - n=3: trigrams
# - n=4: four-grams
# - Returns list of n-grams
# - Used by: Multi-word matching
#
# SECTION 7: KEYWORD WEIGHTING
# ----------------------------
# Implement:
#
# _get_keyword_weight(self, keyword: str) -> float
# - Gets weight for keyword
# - Specific symptoms weigh more:
#   - "chest pain" → 1.5 (specific)
#   - "pain" → 0.5 (general)
# - Returns weight multiplier
# - Used by: Scoring accuracy
#
# _calculate_keyword_specificity(self, keyword: str) -> float
# - Calculates specificity of keyword
# - Rare keywords more specific
# - Common keywords less specific
# - Returns specificity score
#
# SECTION 8: LANGUAGE-SPECIFIC KEYWORDS
# -------------------------------------
# Implement:
#
# _get_keywords_for_language(self, language: str) -> dict
# - Gets keywords for specific language
# - English: from medical_keywords_clean.json
# - Hindi: translated keywords
# - Telugu: translated keywords
# - Returns keyword dict for language
#
# _translate_keyword(self, keyword: str,
#                    target_language: str) -> str
# - Translates keyword to target language
# - Uses language_loader translations
# - Returns translated keyword
#
# SECTION 9: MATCHING STATISTICS
# ------------------------------
# Implement:
#
# get_matching_statistics(self) -> dict
# - Returns keyword matching statistics
# - Includes:
#   - total_matches: int
#   - avg_keywords_per_match: float
#   - top_matched_keywords: list
#   - match_rate: float
#   - by_specialist: dict
# - Used by: System monitoring
#
# log_matching_result(self, symptoms_text: str,
#                     result: dict) -> None
# - Logs keyword matching result
# - Includes:
#   - symptoms (truncated)
#   - keywords matched
#   - scores
#   - top specialist
# - Used by: Debugging
#
# SECTION 10: BATCH MATCHING
# --------------------------
# Implement:
#
# match_keywords_batch(self, symptoms_list: list) -> list
# - Matches keywords for multiple texts
# - Returns list of results
# - Used by: Batch processing
#
# match_keywords_with_details(self, symptoms_text: str) -> dict
# - Matches with detailed breakdown
# - Returns dict:
#   {
#     "matched_keywords": list,
#     "unmatched_words": list,
#     "specialist_scores": dict,
#     "score_breakdown": dict,
#     "top_specialist": str,
#     "confidence": float,
#     "method": "keyword"
#   }
# - Used by: Analysis
#
# SECTION 11: KEYWORD INDEX OPTIMIZATION
# --------------------------------------
# Implement:
#
# _build_keyword_index(self) -> dict
# - Builds optimized keyword index
# - Trie or hash-based for fast lookup
# - Returns optimized index
# - Used by: Fast matching
#
# _optimize_for_lookup(self, keywords: dict) -> dict
# - Optimizes keywords for fast lookup
# - Lowercase all
# - Remove duplicates
# - Build hash map
# - Returns optimized structure
#
# SECTION 12: FALLBACK HANDLING
# -----------------------------
# Implement:
#
# _handle_no_matches(self, keywords: list) -> dict
# - Handles case when no keywords match
# - Returns default result:
#   {
#     "matched_keywords": [],
#     "specialist_scores": {},
#     "top_specialist": None,
#     "confidence": 0.0
#   }
# - Used by: Graceful degradation
#
# _suggest_fallback_specialist(self) -> str
# - Suggests fallback specialist
# - Default: "General Medicine"
# - Returns fallback specialist
# - Used by: No-match scenario
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Keyword matching must be fast (<100ms)
# - Fuzzy matching must handle STT errors
# - Scoring must be accurate
# - All 3 specialists must be supported
# - Multi-word keywords must be prioritized
#
# ERROR HANDLING:
# ---------------
# - Keywords file missing: Log error, use empty dict
# - No matches found: Return None, trigger fallback
# - Invalid keyword format: Skip, log warning
# - Scoring error: Use default scores
#
# PERFORMANCE:
# ============
# - Build index on startup
# - Use hash-based lookup (O(1))
# - Cache frequent symptom patterns
# - Pre-compute keyword weights
#
# LOGGING:
# ========
# Log keyword matching events:
# - "Keyword matching started"
# - "Keywords matched: {count}"
# - "Top specialist: {specialist} (score={score})"
# - "Keyword matching completed"
#
# TESTING CHECKLIST:
# ==================
# □ Keyword mappings loaded
# □ Keyword extraction works
# □ Specialist scoring accurate
# □ Fuzzy matching handles errors
# □ Multi-word keywords matched
# □ Keyword weighting works
# □ Language-specific keywords work
# □ Statistics tracked
# □ Batch matching works
# □ Fallback handling graceful
#
# INTEGRATION:
# ============
# - symptom_mapper.py calls match_keywords()
# - data/medical_keywords_clean.json used as source
# - text_cleaner.py output used as input
# - call_logger.py logs matching events
#
# KEYWORD DATA SOURCE:
# ====================
# Copy from application/medical_keywords_clean.json
# Contains 167K+ symptom → specialist mappings
# Filter to only 3 specialists:
# - General Medicine
# - Cardiology
# - Orthopedics
#
# SCORING ALGORITHM:
# ==================
# For each specialist:
#   score = sum(keyword_weights)
#   confidence = (top_score - second_score) / top_score
#
# EXAMPLE:
# ========
# Input: "I have fever and severe headache"
# Matched keywords: ["fever", "headache"]
# Scores:
#   General Medicine: 2.0 (fever=1.0, headache=1.0)
#   Cardiology: 0.0
#   Orthopedics: 0.0
# Top specialist: General Medicine
# Confidence: 1.0 (no competition)
#
# IMPORTANT NOTES:
# ================
# - Keyword matching is FAST and RELIABLE
# - Always runs first (before SNOMED, ML)
# - Fuzzy matching handles STT errors
# - Weights improve accuracy
# - Test with real symptom descriptions
