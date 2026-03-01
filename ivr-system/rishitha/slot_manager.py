# SLOT_MANAGER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles all slot management operations:
# - Finding available slots
# - Holding slots temporarily during booking
# - Booking slots
# - Releasing held slots
# - Slot cleanup (background thread)
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: SLOT MANAGER CLASS
# -----------------------------
# Create a class called SlotManager with:
#
# __init__(self, config, db_setup)
# - Store config reference
# - Store db_setup reference (for database connection)
# - Define slot settings from config:
#   - SLOT_HOLD_DURATION: 300 seconds (5 minutes)
#   - SLOT_DURATION: 15 minutes
#   - MORNING_SHIFT: "09:00" - "12:00"
#   - AFTERNOON_SHIFT: "12:00" - "17:00"
#   - EVENING_SHIFT: "17:00" - "20:00"
# - Initialize held slots tracking
#
# SECTION 2: GET AVAILABLE SLOTS
# ------------------------------
# Implement:
#
# get_available_slots(self, doctor_id: str, date: str,
#                     shift: str = None) -> list
# - Main entry point for finding slots
# - Query: SELECT * FROM slots
#         WHERE doctor_id = ?
#         AND appointment_date = ?
#         AND status = 'available'
#         AND (shift = ? OR ? IS NULL)
# - Returns list of slot dicts:
#   [
#     {
#       "slot_id": "S000001",
#       "start_time": "09:00",
#       "end_time": "09:15",
#       "shift": "morning",
#       "visit_type": "both"
#     },
#     ...
#   ]
# - Used by: booking_engine.py time slot selection
#
# _query_available_slots(self, doctor_id: str,
#                        date: str) -> list
# - Executes database query for available slots
# - Uses parameterized query
# - Returns list of slot records
#
# SECTION 3: GET AVAILABLE DATES
# ------------------------------
# Implement:
#
# get_available_dates(self, doctor_id: str,
#                     days_ahead: int = 30) -> list
# - Gets available dates for doctor
# - Checks next N days for availability
# - Query: SELECT DISTINCT appointment_date FROM slots
#         WHERE doctor_id = ?
#         AND appointment_date >= date('now')
#         AND appointment_date <= date('now', '+30 days')
#         AND status = 'available'
# - Returns list of dates: ["2026-03-01", "2026-03-02", ...]
# - Used by: booking_engine.py date selection
#
# _check_date_availability(self, doctor_id: str,
#                          date: str) -> bool
# - Checks if date has available slots
# - Query: SELECT COUNT(*) FROM slots
#         WHERE doctor_id = ? AND appointment_date = ?
#         AND status = 'available'
# - Returns True if slots available
#
# SECTION 4: GET AVAILABLE SHIFTS
# -------------------------------
# Implement:
#
# get_available_shifts(self, doctor_id: str,
#                      date: str) -> list
# - Gets available shifts for date
# - Query: SELECT DISTINCT shift FROM slots
#         WHERE doctor_id = ? AND appointment_date = ?
#         AND status = 'available'
# - Returns list: ["morning", "afternoon"]
# - Used by: booking_engine.py shift selection
#
# _count_slots_by_shift(self, doctor_id: str,
#                       date: str) -> dict
# - Counts available slots by shift
# - Returns dict:
#   {
#     "morning": 15,
#     "afternoon": 20,
#     "evening": 10
#   }
# - Used by: Shift availability
#
# SECTION 5: SLOT HOLDING
# -----------------------
# Implement:
#
# hold_slot(self, slot_id: str, session_id: str,
#           duration_seconds: int = None) -> bool
# - Temporarily holds a slot
# - Query: UPDATE slots
#         SET status = 'held',
#             held_until = datetime('now', '+5 minutes'),
#             held_by_session = ?
#         WHERE slot_id = ? AND status = 'available'
# - Returns True if held successfully
# - Returns False if slot not available
# - Used by: booking_engine.py before confirmation
#
# _check_slot_hold_expiry(self, slot_id: str) -> bool
# - Checks if slot hold has expired
# - Query: SELECT held_until FROM slots WHERE slot_id = ?
# - Compares with current time
# - Returns True if expired
#
# release_slot(self, slot_id: str, session_id: str) -> bool
# - Releases held slot
# - Query: UPDATE slots
#         SET status = 'available',
#             held_until = NULL,
#             held_by_session = NULL
#         WHERE slot_id = ? AND held_by_session = ?
# - Returns True if released
# - Used by: Cancellation, timeout
#
# SECTION 6: SLOT BOOKING
# -----------------------
# Implement:
#
# book_slot(self, slot_id: str, patient_id: str,
#           visit_type: str) -> bool
# - Books a slot for patient
# - Query: UPDATE slots
#         SET status = 'booked',
#             booked_by_patient = ?,
#             visit_type = ?,
#             held_until = NULL,
#             held_by_session = NULL
#         WHERE slot_id = ?
# - Returns True if booked successfully
# - Used by: appointment_generator.py
#
# _verify_slot_available(self, slot_id: str) -> bool
# - Verifies slot is available for booking
# - Query: SELECT status FROM slots WHERE slot_id = ?
# - Returns True if status is 'available' or 'held'
#
# SECTION 7: SLOT CLEANUP
# -----------------------
# Implement:
#
# release_expired_holds(self) -> int
# - Releases all expired held slots
# - Query: UPDATE slots
#         SET status = 'available',
#             held_until = NULL,
#             held_by_session = NULL
#         WHERE status = 'held'
#         AND held_until < datetime('now')
# - Returns count of released slots
# - Used by: slot_cleanup.py background thread
#
# cleanup_old_slots(self, days_old: int = 7) -> int
# - Cleans up old past slots
# - Query: DELETE FROM slots
#         WHERE appointment_date < date('now', '-7 days')
#         AND status IN ('booked', 'available')
# - Returns count of deleted slots
# - Used by: Database maintenance
#
# SECTION 8: SLOT STATISTICS
# --------------------------
# Implement:
#
# get_slot_statistics(self, doctor_id: str = None,
#                     date_range: tuple = None) -> dict
# - Returns slot statistics
# - Includes:
#   - total_slots: int
#   - available_slots: int
#   - booked_slots: int
#   - held_slots: int
#   - availability_rate: float
# - Used by: System monitoring
#
# get_slot_utilization(self, doctor_id: str,
#                      date: str) -> float
# - Calculates slot utilization for doctor/date
# - Query:
#   utilization = booked_slots / total_slots * 100
# - Returns utilization percentage
# - Used by: Doctor performance
#
# SECTION 9: SLOT AVAILABILITY CHECK
# ----------------------------------
# Implement:
#
# is_slot_available(self, doctor_id: str, date: str,
#                    time: str) -> bool
# - Checks if specific time slot is available
# - Query: SELECT COUNT(*) FROM slots
#         WHERE doctor_id = ? AND appointment_date = ?
#         AND start_time = ? AND status = 'available'
# - Returns True if available
# - Used by: Specific time request
#
# get_next_available_slot(self, doctor_id: str,
#                         date: str) -> dict or None
# - Gets next available slot for date
# - Query: SELECT * FROM slots
#         WHERE doctor_id = ? AND appointment_date = ?
#         AND status = 'available'
#         ORDER BY start_time ASC
#         LIMIT 1
# - Returns slot dict or None
# - Used by: Quick booking
#
# SECTION 10: BULK SLOT OPERATIONS
# --------------------------------
# Implement:
#
# get_slots_by_ids(self, slot_ids: list) -> list
# - Gets multiple slots by IDs
# - Query: SELECT * FROM slots WHERE slot_id IN (?, ?, ...)
# - Returns list of slots
# - Used by: Batch processing
#
# update_slots_status(self, slot_ids: list,
#                     status: str) -> int
# - Updates status for multiple slots
# - Query: UPDATE slots SET status = ?
#         WHERE slot_id IN (?, ?, ...)
# - Returns count of updated slots
# - Used by: Bulk updates
#
# SECTION 11: SLOT CONFLICT DETECTION
# -----------------------------------
# Implement:
#
# check_slot_conflict(self, doctor_id: str, date: str,
#                     start_time: str, end_time: str) -> bool
# - Checks for scheduling conflicts
# - Query: SELECT COUNT(*) FROM slots
#         WHERE doctor_id = ? AND appointment_date = ?
#         AND start_time = ? AND end_time = ?
#         AND status IN ('booked', 'held')
# - Returns True if conflict exists
# - Used by: Slot creation validation
#
# SECTION 12: SLOT MANAGEMENT
# ---------------------------
# Implement:
#
# start_cleanup_thread(self) -> threading.Thread
# - Starts background cleanup thread
# - Runs every 5 minutes
# - Releases expired holds
# - Returns thread object
# - Used by: main.py startup
#
# _cleanup_loop(self) -> None
# - Background cleanup loop
# - Runs indefinitely
# - Sleeps 5 minutes between runs
# - Releases expired holds each iteration
# - Handles exceptions gracefully
#
# stop_cleanup_thread(self) -> None
# - Stops background cleanup thread
# - Sets stop flag
# - Waits for thread to finish
# - Used by: main.py shutdown
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Slot holding must be atomic (prevent double-booking)
# - Expired holds must be released automatically
# - Slot queries must be fast (<100ms)
# - Background cleanup must run reliably
# - All operations must be transactional
#
# ERROR HANDLING:
# ---------------
# - Slot not found: Return False, log warning
# - Database error: Log error, return False
# - Hold expiry check fails: Log error, continue
# - Cleanup thread crashes: Restart automatically
#
# PERFORMANCE:
# ============
# - Use indexes on doctor_id, appointment_date, status
# - Use connection pooling
# - Cache frequently accessed slots
# - Close connections after use
#
# LOGGING:
# ========
# Log all slot events:
# - "Slot held: slot_id={id}, session={session}"
# - "Slot released: slot_id={id}"
# - "Slot booked: slot_id={id}, patient={id}"
# - "Expired holds released: count={n}"
# - "Cleanup thread started/stopped"
#
# TESTING CHECKLIST:
# ==================
# □ Get available slots works
# □ Get available dates works
# □ Get available shifts works
# □ Slot holding works
# □ Slot release works
# □ Slot booking works
# □ Expired holds released
# □ Old slots cleaned up
# □ Statistics accurate
# □ Cleanup thread runs
# □ Cleanup thread stops
# □ No double-booking
#
# INTEGRATION:
# ============
# - booking_engine.py uses hold_slot(), book_slot()
# - doctor_finder.py uses get_available_slots()
# - slot_cleanup.py uses release_expired_holds()
# - main.py uses start_cleanup_thread()
#
# DATABASE SCHEMA:
# ================
# slots table:
# - slot_id: TEXT PRIMARY KEY
# - doctor_id: TEXT NOT NULL
# - appointment_date: TEXT NOT NULL
# - shift: TEXT NOT NULL
# - start_time: TEXT NOT NULL
# - end_time: TEXT NOT NULL
# - status: TEXT (available/booked/held/unavailable)
# - held_until: TIMESTAMP
# - held_by_session: TEXT
# - booked_by_patient: TEXT
# - visit_type: TEXT
# - created_at: TIMESTAMP
#
# IMPORTANT NOTES:
# ================
# - Slot holding prevents double-booking
# - Hold expires after 5 minutes
# - Background cleanup releases expired holds
# - Use transactions for booking operations
# - Index on status for fast availability checks
