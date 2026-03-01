# WAITLIST_MANAGER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles waitlist management:
# - Adding patients to waitlist
# - Notifying patients when slots available
# - Managing waitlist priority
# - Converting waitlist to appointments
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: WAITLIST MANAGER CLASS
# ---------------------------------
# Create a class called WaitlistManager with:
#
# __init__(self, config, db_setup, patient_manager)
# - Store config reference
# - Store db_setup reference (for database connection)
# - Store patient_manager reference (from shreya)
# - Define waitlist settings:
#   - NOTIFICATION_EXPIRY: 24 hours
#   - MAX_WAITLIST_DAYS: 30 days
# - Initialize waitlist tracking
#
# SECTION 2: ADD TO WAITLIST
# --------------------------
# Implement:
#
# add_to_waitlist(self, patient_id: str, specialist: str,
#                 preferred_doctor_id: str = None) -> str or None
# - Main entry point for adding to waitlist
# - Generates unique waitlist_id (W00001, W00002, etc.)
# - Inserts waitlist record:
#   - patient_id
#   - specialist
#   - preferred_doctor_id (optional)
#   - status: "waiting"
#   - added_at: now
# - Returns waitlist_id if successful
# - Returns None on failure (already on waitlist)
# - Used by: ivr_flow.py when no slots available
#
# _generate_waitlist_id(self) -> str
# - Generates next unique waitlist ID
# - Query: SELECT MAX(waitlist_id) FROM waitlist
# - Increments number, zero-pads
# - Returns "W" + number (e.g., W00123)
#
# _check_duplicate_waitlist(self, patient_id: str,
#                           specialist: str) -> bool
# - Checks if patient already on waitlist for specialist
# - Query: SELECT COUNT(*) FROM waitlist
#         WHERE patient_id = ? AND specialist = ?
#         AND status = 'waiting'
# - Returns True if duplicate
#
# SECTION 3: REMOVE FROM WAITLIST
# -------------------------------
# Implement:
#
# remove_from_waitlist(self, waitlist_id: str) -> bool
# - Removes patient from waitlist
# - Query: UPDATE waitlist
#         SET status = 'expired'
#         WHERE waitlist_id = ?
# - Returns True if removed
# - Used by: Patient no longer interested
#
# remove_patient_waitlist(self, patient_id: str,
#                         specialist: str) -> bool
# - Removes patient from waitlist for specialist
# - Query: UPDATE waitlist
#         SET status = 'expired'
#         WHERE patient_id = ? AND specialist = ?
#         AND status = 'waiting'
# - Returns True if removed
#
# SECTION 4: GET WAITLIST
# -----------------------
# Implement:
#
# get_waitlist_for_specialist(self, specialist: str) -> list
# - Gets waitlist for specialist
# - Query: SELECT w.*, p.name, p.mobile
#         FROM waitlist w
#         JOIN patients p ON w.patient_id = p.patient_id
#         WHERE w.specialist = ? AND w.status = 'waiting'
#         ORDER BY w.added_at ASC
# - Returns list of waitlist entries
# - Used by: Slot availability notification
#
# get_patient_waitlists(self, patient_id: str) -> list
# - Gets all waitlist entries for patient
# - Query: SELECT * FROM waitlist
#         WHERE patient_id = ?
#         AND status IN ('waiting', 'notified')
# - Returns list of waitlist entries
#
# SECTION 5: NOTIFY PATIENT
# -------------------------
# Implement:
#
# notify_patient(self, waitlist_id: str,
#                slot_details: dict) -> bool
# - Notifies patient that slot is available
# - Query: UPDATE waitlist
#         SET status = 'notified',
#             notified_at = datetime('now')
#         WHERE waitlist_id = ?
# - Stores slot details for booking
# - Returns True if notified
# - Used by: When slot becomes available
#
# _send_notification(self, patient_mobile: str,
#                    slot_details: dict) -> bool
# - Sends notification to patient
# - Methods (future implementation):
#   - SMS
#   - Phone call
#   - In-app notification
# - Returns True if sent
#
# SECTION 6: WAITLIST PRIORITY
# ----------------------------
# Implement:
#
# get_next_patient_for_specialist(self, specialist: str,
#                                 doctor_id: str = None) -> dict or None
# - Gets next patient in line for specialist
# - Query: SELECT * FROM waitlist
#         WHERE specialist = ?
#         AND status = 'waiting'
#         AND (preferred_doctor_id = ? OR ? IS NULL)
#         ORDER BY added_at ASC
#         LIMIT 1
# - Returns waitlist entry or None
# - Used by: Slot allocation
#
# get_waitlist_position(self, waitlist_id: str) -> int
# - Gets patient's position in waitlist
# - Query:
#   SELECT COUNT(*) FROM waitlist
#   WHERE specialist = (SELECT specialist FROM waitlist WHERE waitlist_id = ?)
#   AND added_at < (SELECT added_at FROM waitlist WHERE waitlist_id = ?)
#   AND status = 'waiting'
# - Returns position (1-based)
# - Used by: Telling patient their position
#
# SECTION 7: WAITLIST EXPIRY
# --------------------------
# Implement:
#
# expire_old_notifications(self, hours_old: int = 24) -> int
# - Expires old notified entries
# - Query: UPDATE waitlist
#         SET status = 'expired'
#         WHERE status = 'notified'
#         AND notified_at < datetime('now', '-24 hours')
# - Returns count of expired entries
# - Used by: Cleanup thread
#
# cleanup_expired_waitlist(self, days_old: int = 30) -> int
# - Cleans up old waitlist entries
# - Query: DELETE FROM waitlist
#         WHERE status = 'expired'
#         AND added_at < date('now', '-30 days')
# - Returns count of deleted entries
# - Used by: Database maintenance
#
# SECTION 8: WAITLIST STATISTICS
# ------------------------------
# Implement:
#
# get_waitlist_statistics(self) -> dict
# - Returns waitlist statistics
# - Includes:
#   - total_waiting: int
#   - by_specialist: dict
#   - avg_wait_time_hours: float
#   - notification_conversion_rate: float
#   - expiry_rate: float
# - Used by: System monitoring
#
# get_waitlist_count_by_specialist(self, specialist: str) -> int
# - Gets count of patients waiting for specialist
# - Query: SELECT COUNT(*) FROM waitlist
#         WHERE specialist = ? AND status = 'waiting'
# - Returns count
# - Used by: Availability check
#
# SECTION 9: WAITLIST CONVERSION
# ------------------------------
# Implement:
#
# convert_waitlist_to_appointment(self, waitlist_id: str,
#                                  slot_id: str) -> str or None
# - Converts waitlist entry to appointment
# - Steps:
#   1. Get waitlist entry
#   2. Create appointment
#   3. Update waitlist status to 'booked'
#   4. Return appointment_id
# - Returns appointment_id if successful
# - Returns None on failure
# - Used by: When patient confirms from waitlist
#
# SECTION 10: WAITLIST SEARCH
# ---------------------------
# Implement:
#
# search_waitlist(self, patient_mobile: str = None,
#                 specialist: str = None) -> list
# - Searches waitlist by criteria
# - Returns list of matching entries
# - Used by: Operator assistance
#
# get_waitlist_by_date_range(self, start_date: str,
#                            end_date: str) -> list
# - Gets waitlist entries by date range
# - Query: SELECT * FROM waitlist
#         WHERE added_at BETWEEN ? AND ?
# - Returns list of entries
# - Used by: Date-based analysis
#
# SECTION 11: WAITLIST NOTIFICATION PREFERENCES
# ---------------------------------------------
# Implement:
#
# set_notification_preference(self, waitlist_id: str,
#                             prefer_sms: bool = False,
#                             prefer_call: bool = True) -> bool
# - Sets patient's notification preference
# - Query: UPDATE waitlist
#         SET prefer_sms = ?, prefer_call = ?
#         WHERE waitlist_id = ?
# - Returns True if updated
#
# get_notification_preference(self, waitlist_id: str) -> dict
# - Gets patient's notification preference
# - Returns dict:
#   {
#     "prefer_sms": bool,
#     "prefer_call": bool
#   }
#
# SECTION 12: WAITLIST REPORTS
# ----------------------------
# Implement:
#
# generate_waitlist_report(self, specialist: str = None,
#                         days: int = 30) -> dict
# - Generates waitlist report
# - Includes:
#   - total_entries: int
#   - converted_to_appointments: int
#   - expired: int
#   - still_waiting: int
#   - avg_wait_time: float
# - Used by: Management reporting
#
# get_waitlist_trends(self, days: int = 30) -> dict
# - Gets waitlist trends over time
# - Returns dict:
#   {
#     "daily_counts": list,
#     "by_specialist": dict,
#     "conversion_rate": float
#   }
# - Used by: Trend analysis
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Waitlist must be FIFO (first in, first out)
# - Notifications must be sent when slots available
# - Old notifications must expire automatically
# - Patients can have multiple waitlist entries
# - All operations must be logged
#
# ERROR HANDLING:
# ---------------
# - Duplicate waitlist: Return None, log warning
# - Patient not found: Return False, log error
# - Database error: Log error, return False
# - Notification fails: Log error, retry later
#
# PERFORMANCE:
# ============
# - Use indexes on specialist, status, patient_id
# - Use connection pooling
# - Close connections after use
# - Cache frequent waitlist queries
#
# LOGGING:
# ========
# Log all waitlist events:
# - "Patient added to waitlist: waitlist_id={id}"
# - "Patient notified: waitlist_id={id}"
# - "Waitlist converted to appointment: appointment_id={id}"
# - "Waitlist expired: count={n}"
#
# TESTING CHECKLIST:
# ==================
# □ Add to waitlist works
# □ Remove from waitlist works
# □ Get waitlist works
# □ Notify patient works
# □ Waitlist priority correct (FIFO)
# □ Old notifications expire
# □ Waitlist conversion works
# □ Statistics accurate
# □ Search works
# □ Reports generate correctly
#
# INTEGRATION:
# ============
# - booking_engine.py checks waitlist when no slots
# - slot_manager.py notifies when slot available
# - patient_manager.py used for patient lookup
# - call_logger.py logs waitlist events
#
# DATABASE SCHEMA:
# ================
# waitlist table:
# - waitlist_id: TEXT PRIMARY KEY
# - patient_id: TEXT NOT NULL
# - specialist: TEXT NOT NULL
# - preferred_doctor_id: TEXT
# - added_at: TIMESTAMP
# - status: TEXT (waiting/notified/booked/expired)
# - notified_at: TIMESTAMP
#
# WAITLIST ID FORMAT:
# ===================
# Prefix: "W"
# Number: Zero-padded to 5 digits
# Examples: W00001, W00002, ..., W99999
#
# WAITLIST FLOW:
# ==============
# 1. Patient requests specialist → No slots → Add to waitlist
# 2. Slot becomes available → Get next patient from waitlist
# 3. Notify patient → Patient confirms → Convert to appointment
# 4. Patient doesn't respond → Expire after 24 hours
# 5. Move to next patient in waitlist
#
# IMPORTANT NOTES:
# ================
# - FIFO ordering (first come, first served)
# - Notifications expire after 24 hours
# - Patients can be on multiple waitlists
# - Clean up old entries regularly
# - Track conversion rate for analytics
