# DB_SEEDER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles initial database seeding:
# - Seeding doctor data
# - Generating time slots for doctors
# - Initial data population
# - Reference data management
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: DATABASE SEEDER CLASS
# --------------------------------
# Create a class called DatabaseSeeder with:
#
# __init__(self, config, db_setup)
# - Store config reference
# - Store db_setup reference (for database connection)
# - Define seed data sources:
#   - specialists_grouped.csv (from application/)
#   - Reference doctor data
# - Define slot generation settings:
#   - days_ahead: 30 days
#   - slot_duration: 15 minutes
#   - shifts: morning, afternoon, evening
#
# SECTION 2: DOCTOR SEEDING
# -------------------------
# Implement:
#
# seed_doctors(self, specialists: list = None) -> int
# - Main entry point for doctor seeding
# - If specialists provided: Seed only those
# - If None: Seed all 3 specialists
# - Steps:
#   1. Clear existing doctors (optional)
#   2. Generate doctor data for each specialist
#   3. Insert doctors into database
#   4. Return count of seeded doctors
# - Used by: Initial database setup
#
# _generate_doctor_data(self, specialist: str,
#                       count: int = 100) -> list
# - Generates fake doctor data for specialist
# - Each doctor has:
#   - doctor_id: Auto-generated (D00001, D00002, etc.)
#   - name: Fake Indian name
#   - specialist: Provided specialist
#   - qualification: Random from list
#   - experience_years: Random 3-30
#   - available_days: "Mon,Tue,Wed,Thu,Fri"
# - Returns list of doctor dicts
#
# _insert_doctors(self, doctors: list) -> int
# - Inserts doctors into database
# - Query: INSERT INTO doctors (...) VALUES (...)
# - Uses batch insert for efficiency
# - Returns count of inserted doctors
#
# SECTION 3: SLOT GENERATION
# --------------------------
# Implement:
#
# generate_slots_for_doctor(self, doctor_id: str,
#                           days_ahead: int = 30) -> int
# - Generates time slots for a doctor
# - For each day in next N days:
#   1. Check if doctor available (available_days)
#   2. Generate slots for each shift:
#      - Morning: 9:00 - 12:00 (12 slots of 15 min)
#      - Afternoon: 12:00 - 17:00 (20 slots of 15 min)
#      - Evening: 17:00 - 20:00 (12 slots of 15 min)
#   3. Insert slots into database
# - Returns count of generated slots
# - Used by: Doctor slot initialization
#
# _generate_slots_for_day(self, doctor_id: str,
#                         date: str, shift: str) -> list
# - Generates slots for specific day and shift
# - Shift configurations:
#   - morning: 09:00-12:00 (12 slots)
#   - afternoon: 12:00-17:00 (20 slots)
#   - evening: 17:00-20:00 (12 slots)
# - Returns list of slot dicts
#
# _insert_slots(self, slots: list) -> int
# - Inserts slots into database
# - Query: INSERT INTO slots (...) VALUES (...)
# - Uses batch insert for efficiency
# - Returns count of inserted slots
#
# SECTION 4: BULK SLOT GENERATION
# -------------------------------
# Implement:
#
# generate_all_slots(self, days_ahead: int = 30) -> int
# - Generates slots for all doctors
# - Iterates through all doctors
# - Calls generate_slots_for_doctor() for each
# - Returns total count of generated slots
# - Used by: Initial slot population
#
# regenerate_slots(self, doctor_id: str = None) -> int
# - Regenerates slots (clears existing, generates new)
# - If doctor_id provided: Only for that doctor
# - If None: For all doctors
# - Returns count of generated slots
# - Used by: Slot reset
#
# SECTION 5: SEED DATA SOURCES
# ----------------------------
# Implement:
#
# load_specialists_from_csv(self, csv_path: str) -> list
# - Loads specialist data from CSV
# - Source: application/specialists_grouped.csv
# - Filters to only 3 specialists:
#   - General Medicine
#   - Cardiology
#   - Orthopedics
# - Returns list of specialist names
#
# load_reference_doctors(self, csv_path: str) -> list
# - Loads reference doctor data from CSV
# - Source: Custom CSV with doctor templates
# - Returns list of doctor templates
# - Used by: Realistic doctor names
#
# SECTION 6: NAME GENERATION
# --------------------------
# Implement:
#
# _generate_indian_name(self, gender: str = None) -> str
# - Generates fake Indian name
# - Uses common Indian first/last names
# - Examples:
#   - Male: "Rajesh Kumar", "Mohammed Ahmed"
#   - Female: "Priya Sharma", "Lakshmi Reddy"
# - Returns generated name
#
# _get_random_qualification(self) -> str
# - Gets random medical qualification
# - Options:
#   - "MBBS"
#   - "MBBS, MD"
#   - "MBBS, MS"
#   - "MBBS, MD, DM"
#   - "MBBS, MS, MCh"
# - Returns qualification string
#
# SECTION 7: SEED VALIDATION
# --------------------------
# Implement:
#
# validate_seed_data(self) -> dict
# - Validates seeded data
# - Checks:
#   - Doctors exist for all specialists
#   - Slots generated for all doctors
#   - No duplicate doctor IDs
#   - No duplicate slots
# - Returns validation report:
#   {
#     "valid": bool,
#     "errors": list,
#     "warnings": list
#   }
# - Used by: Seed verification
#
# check_seed_status(self) -> dict
# - Checks current seed status
# - Returns dict:
#   {
#     "doctors_seeded": bool,
#     "slots_seeded": bool,
#     "doctor_count": int,
#     "slot_count": int,
#     "last_seed_date": timestamp
#   }
# - Used by: Seed state check
#
# SECTION 8: SEED CLEANUP
# -----------------------
# Implement:
#
# clear_all_seeds(self) -> None
# - Clears all seeded data
# - Deletes all doctors
# - Deletes all slots
# - Resets counters
# - Used by: Re-seeding
#
# clear_old_slots(self, days_old: int = 7) -> int
# - Clears old past slots
# - Query: DELETE FROM slots
#         WHERE appointment_date < date('now', '-7 days')
# - Returns count of deleted slots
# - Used by: Slot cleanup
#
# SECTION 9: SEED STATISTICS
# --------------------------
# Implement:
#
# get_seed_statistics(self) -> dict
# - Returns seed statistics
# - Includes:
#   - total_doctors: int
#   - total_slots: int
#   - by_specialist: dict
#   - by_shift: dict
#   - avg_slots_per_doctor: float
# - Used by: System monitoring
#
# log_seed_event(self, event_type: str,
#                details: dict) -> None
# - Logs seeding event
# - event_type:
#   - "doctors_seeded"
#   - "slots_generated"
#   - "seed_validated"
#   - "seed_cleared"
# - Used by: Audit trail
#
# SECTION 10: INCREMENTAL SEEDING
# -------------------------------
# Implement:
#
# seed_new_doctor(self, specialist: str,
#                 doctor_data: dict) -> str
# - Seeds a single new doctor
# - Generates doctor_id
# - Inserts doctor record
# - Generates slots for next 30 days
# - Returns doctor_id
# - Used by: Adding doctors dynamically
#
# update_doctor_slots(self, doctor_id: str,
#                     new_available_days: list) -> int
# - Updates doctor's available days
# - Regenerates slots based on new days
# - Returns count of updated slots
# - Used by: Schedule changes
#
# SECTION 11: SEED IMPORT/EXPORT
# ------------------------------
# Implement:
#
# export_seed_data(self, output_path: str) -> bool
# - Exports seed data to file
# - Includes doctors and slot templates
# - Saves to output_path
# - Returns True if successful
# - Used by: Backup, migration
#
# import_seed_data(self, input_path: str) -> int
# - Imports seed data from file
# - Loads doctors and slots
# - Inserts into database
# - Returns count of imported records
# - Used by: Data restore
#
# SECTION 12: COMMAND-LINE INTERFACE
# ----------------------------------
# Implement:
#
# run_seed_command(self, args: list) -> int
# - Command-line interface for seeding
# - Commands:
#   - "seed doctors" - Seed doctors
#   - "seed slots" - Generate slots
#   - "seed all" - Seed everything
#   - "clear" - Clear all seeds
#   - "status" - Check seed status
# - Returns exit code (0=success)
# - Used by: python db_seeder.py seed all
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Doctor IDs must be unique
# - Slot IDs must be unique
# - Slots must match doctor availability
# - Seeding must be idempotent (safe to run multiple times)
# - All operations must be logged
#
# ERROR HANDLING:
# ---------------
# - Duplicate doctor: Skip, log warning
# - Slot generation fails: Log error, continue
# - Database error: Rollback, log critical
# - Invalid data: Skip record, log warning
#
# PERFORMANCE:
# ============
# - Use batch inserts (100 records at a time)
# - Use transactions for atomicity
# - Generate slots in parallel (threading)
# - Close connections after use
#
# LOGGING:
# ========
# Log all seeding events:
# - "Seeding started: {type}"
# - "Doctors seeded: {count}"
# - "Slots generated: {count}"
# - "Seeding completed"
# - "Seed validation: {status}"
#
# TESTING CHECKLIST:
# ==================
# □ Doctor seeding works
# □ Slot generation works
# □ Doctor IDs unique
# □ Slot IDs unique
# □ Slots match availability
# □ Validation accurate
# □ Cleanup works
# □ Statistics accurate
# □ Import/export works
# □ Command-line works
#
# INTEGRATION:
# ============
# - main.py can call seed_doctors() on first run
# - slot_manager.py uses seeded slots
# - doctor_finder.py uses seeded doctors
# - db_setup.py creates tables before seeding
#
# SEED DATA VOLUME:
# =================
# Expected:
# - Doctors: 100 per specialist × 3 = 300 doctors
# - Slots per doctor per day: 44 slots (12+20+12)
# - Days: 30 days
# - Total slots: 300 × 44 × 30 = 396,000 slots
#
# SEEDING TIME:
# =============
# Expected:
# - Doctors: < 1 second
# - Slots: 10-30 seconds (batch insert)
# - Total: < 1 minute
#
# IMPORTANT NOTES:
# ================
# - Run seeding only once (initial setup)
# - Safe to run multiple times (idempotent)
# - Generates realistic fake data
# - Slots match doctor availability
# - Use batch operations for speed
