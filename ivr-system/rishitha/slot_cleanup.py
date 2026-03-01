# SLOT_CLEANUP.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles background slot cleanup:
# - Releasing expired held slots
# - Cleaning up old past slots
# - Running as background thread
# - Automatic cleanup scheduling
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: SLOT CLEANUP CLASS
# -----------------------------
# Create a class called SlotCleanup with:
#
# __init__(self, config, db_setup)
# - Store config reference
# - Store db_setup reference (for database connection)
# - Define cleanup settings from config:
#   - SLOT_CLEANUP_INTERVAL: 300 seconds (5 minutes)
#   - SLOT_HOLD_DURATION: 300 seconds (5 minutes)
#   - OLD_SLOT_DAYS: 7 days
# - Initialize thread control variables
# - Set stop_flag = False
#
# SECTION 2: CLEANUP THREAD
# -------------------------
# Implement:
#
# start_cleanup_thread(self) -> threading.Thread
# - Main entry point to start cleanup
# - Creates new daemon thread
# - Thread runs cleanup_loop() method
# - Returns thread object
# - Used by: main.py startup
#
# _cleanup_loop(self) -> None
# - Main cleanup loop (runs in background)
# - While not stop_flag:
#   1. Sleep for CLEANUP_INTERVAL
#   2. Call release_expired_holds()
#   3. Call cleanup_old_slots()
#   4. Log cleanup statistics
#   5. Handle any exceptions
# - Runs indefinitely until stopped
#
# stop_cleanup_thread(self, timeout_seconds: int = 10) -> bool
# - Stops the cleanup thread
# - Sets stop_flag = True
# - Waits for thread to finish
# - Times out after timeout_seconds
# - Returns True if stopped successfully
# - Used by: main.py shutdown
#
# SECTION 3: RELEASE EXPIRED HOLDS
# --------------------------------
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
# - Logs: "Released {count} expired holds"
# - Used by: cleanup_loop()
#
# _get_expired_hold_count(self) -> int
# - Gets count of expired holds (for logging)
# - Query: SELECT COUNT(*) FROM slots
#         WHERE status = 'held'
#         AND held_until < datetime('now')
# - Returns count
#
# SECTION 4: CLEANUP OLD SLOTS
# ----------------------------
# Implement:
#
# cleanup_old_slots(self, days_old: int = 7) -> int
# - Cleans up old past slots
# - Query: DELETE FROM slots
#         WHERE appointment_date < date('now', '-7 days')
#         AND status IN ('available', 'booked')
# - Returns count of deleted slots
# - Logs: "Deleted {count} old slots"
# - Used by: cleanup_loop()
#
# _get_old_slot_count(self, days_old: int) -> int
# - Gets count of old slots (for logging)
# - Query: SELECT COUNT(*) FROM slots
#         WHERE appointment_date < date('now', '-7 days')
# - Returns count
#
# SECTION 5: CLEANUP STATISTICS
# -----------------------------
# Implement:
#
# get_cleanup_statistics(self) -> dict
# - Returns cleanup statistics
# - Includes:
#   - total_runs: int
#   - last_run_time: timestamp
#   - last_holds_released: int
#   - last_slots_deleted: int
#   - total_holds_released: int
#   - total_slots_deleted: int
#   - avg_run_duration_ms: float
# - Used by: System monitoring
#
# log_cleanup_run(self, holds_released: int,
#                 slots_deleted: int,
#                 duration_ms: float) -> None
# - Logs cleanup run statistics
# - Includes:
#   - holds_released count
#   - slots_deleted count
#   - duration in ms
#   - timestamp
# - Used by: Audit trail
#
# SECTION 6: ERROR HANDLING
# -------------------------
# Implement:
#
# _handle_cleanup_error(self, error: Exception) -> None
# - Handles errors during cleanup
# - Logs error with stack trace
# - Continues cleanup (don't stop thread)
# - Prevents thread crash
#
# _handle_database_error(self, error: Exception) -> None
# - Handles database errors during cleanup
# - Logs error
# - Retries once after 1 second
# - If still fails: Log and continue
#
# SECTION 7: MANUAL CLEANUP
# -------------------------
# Implement:
#
# run_manual_cleanup(self) -> dict
# - Runs cleanup manually (on-demand)
# - Calls release_expired_holds()
# - Calls cleanup_old_slots()
# - Returns results dict:
#   {
#     "holds_released": int,
#     "slots_deleted": int,
#     "duration_ms": float
#   }
# - Used by: Operator maintenance
#
# cleanup_specific_doctor(self, doctor_id: str,
#                         days_old: int = 7) -> int
# - Cleans up slots for specific doctor
# - Query: DELETE FROM slots
#         WHERE doctor_id = ?
#         AND appointment_date < date('now', '-7 days')
# - Returns count of deleted slots
# - Used by: Doctor-specific cleanup
#
# SECTION 8: CLEANUP SCHEDULING
# -----------------------------
# Implement:
#
# set_cleanup_interval(self, interval_seconds: int) -> None
# - Sets cleanup interval
# - Updates CLEANUP_INTERVAL setting
# - Used by: Configuration change
#
# get_next_cleanup_time(self) -> datetime
# - Gets next scheduled cleanup time
# - Returns datetime of next cleanup
# - Used by: Status display
#
# SECTION 9: CLEANUP PRIORITIES
# -----------------------------
# Implement:
#
# set_cleanup_priority(self, priority: str) -> None
# - Sets cleanup priority
# - Options:
#   - "holds_first": Release holds before deleting old slots
#   - "slots_first": Delete old slots before releasing holds
#   - "balanced": Do both equally (default)
# - Used by: Optimization
#
# _run_priority_cleanup(self, priority: str) -> dict
# - Runs cleanup based on priority
# - Returns results dict
#
# SECTION 10: CLEANUP NOTIFICATIONS
# ---------------------------------
# Implement:
#
# notify_on_large_cleanup(self, threshold: int = 100) -> None
# - Notifies if cleanup is large
# - If holds_released > threshold: Log warning
# - If slots_deleted > threshold: Log warning
# - Used by: Monitoring unusual patterns
#
# _send_cleanup_report(self, report: dict) -> None
# - Sends cleanup report (if configured)
# - Daily/weekly summary
# - Used by: Admin reporting
#
# SECTION 11: CLEANUP VALIDATION
# ------------------------------
# Implement:
#
# validate_cleanup_results(self, results: dict) -> bool
# - Validates cleanup results
# - Checks:
#   - No active slots deleted
#   - No future slots deleted
#   - Holds released correctly
# - Returns True if valid
# - Used by: Quality check
#
# check_cleanup_health(self) -> dict
# - Checks cleanup system health
# - Returns dict:
#   {
#     "thread_running": bool,
#     "last_run_success": bool,
#     "last_run_time": timestamp,
#     "errors_last_24h": int
#   }
# - Used by: Health monitoring
#
# SECTION 12: COMMAND-LINE INTERFACE
# ----------------------------------
# Implement:
#
# run_cleanup_command(self, args: list) -> int
# - Command-line interface for cleanup
# - Commands:
#   - "start" - Start cleanup thread
#   - "stop" - Stop cleanup thread
#   - "run" - Run manual cleanup
#   - "status" - Check cleanup status
# - Returns exit code (0=success)
# - Used by: python slot_cleanup.py status
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Cleanup thread must run continuously
# - Expired holds must be released within 5 minutes
# - Old slots must be cleaned up weekly
# - Thread must stop gracefully on shutdown
# - All cleanup operations must be logged
#
# ERROR HANDLING:
# ---------------
# - Database error: Retry once, log, continue
# - Thread crash: Log critical, restart thread
# - Cleanup fails: Log error, continue next cycle
# - Timeout: Log warning, continue
#
# PERFORMANCE:
# ============
# - Run cleanup in background (don't block calls)
# - Use efficient database queries
# - Index on status and appointment_date
# - Batch operations when possible
#
# LOGGING:
# ========
# Log all cleanup events:
# - "Cleanup thread started"
# - "Cleanup run: released {n} holds, deleted {n} slots"
# - "Cleanup thread stopped"
# - "Cleanup error: {error}"
# - "Large cleanup detected: {count} items"
#
# TESTING CHECKLIST:
# ==================
# □ Cleanup thread starts
# □ Cleanup thread runs periodically
# □ Expired holds released
# □ Old slots deleted
# □ Cleanup thread stops gracefully
# □ Statistics tracked
# □ Errors handled
# □ Manual cleanup works
# □ Health check works
# □ Command-line works
#
# INTEGRATION:
# ============
# - main.py calls start_cleanup_thread() on startup
# - main.py calls stop_cleanup_thread() on shutdown
# - slot_manager.py uses same cleanup logic
# - call_logger.py logs cleanup events
#
# CLEANUP SCHEDULE:
# =================
# Default: Every 5 minutes
# - Releases expired holds
# - Deletes slots older than 7 days
#
# HOLD EXPIRY:
# ============
# Default: 5 minutes
# - Slots held during booking
# - Released if not confirmed in time
#
# IMPORTANT NOTES:
# ================
# - Runs as background daemon thread
# - Don't block main call processing
# - Handle all exceptions (don't crash)
# - Log cleanup statistics
# - Stop gracefully on shutdown
