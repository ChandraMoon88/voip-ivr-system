# DOCTOR_FINDER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles all doctor-related database queries:
# - Finding doctors by specialist
# - Getting doctor details
# - Checking doctor availability
# - Doctor search and filtering
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: DOCTOR FINDER CLASS
# ------------------------------
# Create a class called DoctorFinder with:
#
# __init__(self, config, db_setup)
# - Store config reference
# - Store db_setup reference (for database connection)
# - Define supported specialists:
#   - "General Medicine"
#   - "Cardiology"
#   - "Orthopedics"
# - Initialize doctor cache (optional)
#
# SECTION 2: FIND DOCTORS BY SPECIALIST
# -------------------------------------
# Implement:
#
# find_doctors_by_specialist(self, specialist: str,
#                            limit: int = 10) -> list
# - Main entry point for finding doctors
# - Query: SELECT * FROM doctors WHERE specialist = ? LIMIT ?
# - Returns list of doctor dicts:
#   [
#     {
#       "doctor_id": "D00001",
#       "name": "Dr. Rajesh Kumar",
#       "specialist": "General Medicine",
#       "qualification": "MBBS, MD",
#       "experience_years": 15,
#       "available_days": "Mon,Tue,Wed,Thu,Fri"
#     },
#     ...
#   ]
# - Used by: booking_engine.py doctor selection
#
# _query_doctors(self, specialist: str,
#                limit: int) -> list
# - Executes database query for doctors
# - Uses parameterized query (prevent SQL injection)
# - Returns list of doctor records
#
# SECTION 3: GET DOCTOR DETAILS
# -----------------------------
# Implement:
#
# get_doctor_by_id(self, doctor_id: str) -> dict or None
# - Gets detailed information for a doctor
# - Query: SELECT * FROM doctors WHERE doctor_id = ?
# - Returns doctor dict or None if not found
# - Used by: Doctor verification
#
# get_doctor_name(self, doctor_id: str) -> str or None
# - Gets doctor's name only
# - Query: SELECT name FROM doctors WHERE doctor_id = ?
# - Returns name string or None
# - Used by: Announcement to patient
#
# get_doctor_qualification(self, doctor_id: str) -> str or None
# - Gets doctor's qualifications
# - Query: SELECT qualification FROM doctors WHERE doctor_id = ?
# - Returns qualification string or None
# - Used by: Doctor introduction
#
# SECTION 4: CHECK DOCTOR AVAILABILITY
# ------------------------------------
# Implement:
#
# is_doctor_available(self, doctor_id: str,
#                     date: str) -> bool
# - Checks if doctor is available on date
# - Checks available_days
# - Checks if date is valid day for doctor
# - Returns True if available
# - Used by: Slot availability
#
# _get_available_days_for_doctor(self, doctor_id: str) -> list
# - Gets doctor's available days
# - Query: SELECT available_days FROM doctors WHERE doctor_id = ?
# - Returns list: ["Mon", "Tue", "Wed", "Thu", "Fri"]
#
# _is_date_valid_for_doctor(self, doctor_id: str,
#                           date: str) -> bool
# - Checks if date falls on doctor's available day
# - Gets day of week from date
# - Checks against available_days
# - Returns True if valid
#
# SECTION 5: DOCTOR SEARCH
# ------------------------
# Implement:
#
# search_doctors(self, name_fragment: str,
#                limit: int = 10) -> list
# - Searches doctors by name
# - Query: SELECT * FROM doctors
#         WHERE name LIKE ? LIMIT ?
# - Returns list of matching doctors
# - Used by: Operator assistance
#
# find_doctor_by_specialist_and_name(self, specialist: str,
#                                    name: str) -> dict or None
# - Finds doctor by specialist and name
# - Query: SELECT * FROM doctors
#         WHERE specialist = ? AND name LIKE ?
# - Returns doctor dict or None
# - Used by: Specific doctor request
#
# SECTION 6: DOCTOR STATISTICS
# ----------------------------
# Implement:
#
# get_doctor_count_by_specialist(self, specialist: str) -> int
# - Gets count of doctors for specialist
# - Query: SELECT COUNT(*) FROM doctors WHERE specialist = ?
# - Returns count
# - Used by: Availability check
#
# get_all_doctors_count(self) -> int
# - Gets total count of all doctors
# - Query: SELECT COUNT(*) FROM doctors
# - Returns count
# - Used by: System statistics
#
# get_doctors_by_experience(self, min_years: int,
#                           max_years: int) -> list
# - Filters doctors by experience
# - Query: SELECT * FROM doctors
#         WHERE experience_years BETWEEN ? AND ?
# - Returns list of doctors
# - Used by: Experience-based selection
#
# SECTION 7: DOCTOR SCHEDULE
# --------------------------
# Implement:
#
# get_doctor_schedule(self, doctor_id: str,
#                     date: str) -> dict
# - Gets doctor's schedule for date
# - Query: SELECT * FROM slots
#         WHERE doctor_id = ? AND appointment_date = ?
# - Returns schedule dict:
#   {
#     "total_slots": int,
#     "available_slots": int,
#     "booked_slots": int,
#     "slots": list
#   }
# - Used by: Availability display
#
# get_doctor_appointments(self, doctor_id: str,
#                         date: str) -> list
# - Gets doctor's appointments for date
# - Query: SELECT * FROM appointments
#         WHERE doctor_id = ? AND appointment_date = ?
# - Returns list of appointments
# - Used by: Schedule overview
#
# SECTION 8: POPULAR DOCTORS
# --------------------------
# Implement:
#
# get_popular_doctors(self, specialist: str,
#                     limit: int = 5) -> list
# - Gets most popular doctors
# - Query: SELECT d.*, COUNT(a.appointment_id) as appointment_count
#         FROM doctors d
#         LEFT JOIN appointments a ON d.doctor_id = a.doctor_id
#         WHERE d.specialist = ?
#         GROUP BY d.doctor_id
#         ORDER BY appointment_count DESC
#         LIMIT ?
# - Returns list of popular doctors
# - Used by: Recommendation
#
# get_top_rated_doctors(self, specialist: str,
#                       limit: int = 5) -> list
# - Gets top-rated doctors (if rating system implemented)
# - Returns list of doctors
# - Used by: Quality-based selection
#
# SECTION 9: NEW DOCTORS
# ----------------------
# Implement:
#
# get_new_doctors(self, specialist: str,
#                 days: int = 30, limit: int = 5) -> list
# - Gets recently added doctors
# - Query: SELECT * FROM doctors
#         WHERE specialist = ?
#         AND created_at >= date('now', '-30 days')
#         ORDER BY created_at DESC
#         LIMIT ?
# - Returns list of new doctors
# - Used by: Fresh options
#
# SECTION 10: DOCTOR VERIFICATION
# -------------------------------
# Implement:
#
# verify_doctor_exists(self, doctor_id: str) -> bool
# - Verifies doctor exists in database
# - Query: SELECT COUNT(*) FROM doctors WHERE doctor_id = ?
# - Returns True if exists
# - Used by: Validation
#
# verify_doctor_specialist(self, doctor_id: str,
#                          specialist: str) -> bool
# - Verifies doctor has specified specialist
# - Query: SELECT COUNT(*) FROM doctors
#         WHERE doctor_id = ? AND specialist = ?
# - Returns True if matches
# - Used by: Specialist verification
#
# SECTION 11: BATCH DOCTOR OPERATIONS
# -----------------------------------
# Implement:
#
# get_doctors_by_ids(self, doctor_ids: list) -> list
# - Gets multiple doctors by IDs
# - Query: SELECT * FROM doctors WHERE doctor_id IN (?, ?, ...)
# - Returns list of doctors
# - Used by: Batch processing
#
# get_all_doctors_for_specialists(self, specialists: list) -> list
# - Gets all doctors for multiple specialists
# - Query: SELECT * FROM doctors WHERE specialist IN (?, ?, ...)
# - Returns list of doctors
# - Used by: Multi-specialist query
#
# SECTION 12: DOCTOR STATISTICS
# -----------------------------
# Implement:
#
# get_doctor_statistics(self) -> dict
# - Returns doctor statistics
# - Includes:
#   - total_doctors: int
#   - by_specialist: dict
#   - avg_experience_years: float
#   - newest_doctor: dict
#   - most_experienced: dict
# - Used by: System monitoring
#
# log_doctor_query(self, specialist: str,
#                  result_count: int) -> None
# - Logs doctor query event
# - Includes:
#   - specialist queried
#   - number of results
#   - timestamp
# - Used by: Usage tracking
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Queries must be fast (<100ms)
# - Results must be accurate
# - All 3 specialists must be supported
# - Doctor data must be up-to-date
# - All operations must be read-only (no modifications)
#
# ERROR HANDLING:
# ---------------
# - Doctor not found: Return None, don't log (normal)
# - Database error: Log error, return empty list
# - Invalid specialist: Return empty list
# - Connection failed: Log error, retry once
#
# PERFORMANCE:
# ============
# - Use indexes on specialist, doctor_id
# - Cache frequently accessed doctors
# - Use connection pooling
# - Close connections after use
#
# LOGGING:
# ========
# Log doctor query events:
# - "Doctor query: specialist={specialist}"
# - "Found {count} doctors"
# - "Doctor lookup: doctor_id={id}"
# - "Doctor search: name={name}"
#
# TESTING CHECKLIST:
# ==================
# □ Find doctors by specialist works
# □ Get doctor by ID works
# □ Doctor availability check works
# □ Doctor search works
# □ Doctor statistics accurate
# □ Doctor schedule works
# □ Popular doctors query works
# □ Doctor verification works
# □ Batch operations work
# □ All queries fast
#
# INTEGRATION:
# ============
# - booking_engine.py calls find_doctors_by_specialist()
# - slot_manager.py uses is_doctor_available()
# - db_seeder.py populates doctor data
# - db_setup.py creates doctors table
#
# DATABASE SCHEMA:
# ================
# doctors table:
# - doctor_id: TEXT PRIMARY KEY
# - name: TEXT NOT NULL
# - specialist: TEXT NOT NULL
# - qualification: TEXT
# - experience_years: INTEGER
# - available_days: TEXT (comma-separated)
# - created_at: TIMESTAMP
#
# EXAMPLE QUERIES:
# ================
# Find Cardiologists:
# SELECT * FROM doctors WHERE specialist = 'Cardiology' LIMIT 10
#
# Get doctor details:
# SELECT * FROM doctors WHERE doctor_id = 'D00001'
#
# Check availability:
# SELECT available_days FROM doctors WHERE doctor_id = 'D00001'
#
# IMPORTANT NOTES:
# ================
# - All queries are read-only
# - Use parameterized queries (security)
# - Close database connections
# - Cache results when appropriate
# - Index on specialist for fast lookup
