# DB_SETUP.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file handles all database setup and initialization:
# - Creating database tables
# - Creating indexes for performance
# - Database schema management
# - Database connection management
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: DATABASE INITIALIZATION
# ----------------------------------
# Create a function called initialize_database() -> bool:
#
# What it should do:
# - Get database path from config
# - Create database file if doesn't exist
# - Create all required tables (if not exist)
# - Create all indexes (if not exist)
# - Return True if successful, False on failure
#
# Tables to create (in order):
# 1. patients
# 2. doctors
# 3. slots
# 4. appointments
# 5. waitlist
# 6. call_sessions (optional, for tracking active calls)
#
# Log: "Database initialized at {path}"
#
# SECTION 2: PATIENTS TABLE
# -------------------------
# Create patients table with:
#
# CREATE TABLE patients (
#     patient_id TEXT PRIMARY KEY,
#     name TEXT NOT NULL,
#     mobile TEXT NOT NULL UNIQUE,
#     age INTEGER,
#     gender TEXT CHECK(gender IN ('M', 'F', 'O')),
#     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
#     updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
# );
#
# patient_id format: "P" + zero-padded number (P00001, P00002, etc.)
# mobile: 10-digit Indian mobile number
# gender: 'M' for Male, 'F' for Female, 'O' for Other
#
# Create indexes:
# - idx_patients_mobile ON patients(mobile)
# - idx_patients_name ON patients(name)
#
# SECTION 3: DOCTORS TABLE
# ------------------------
# Create doctors table with:
#
# CREATE TABLE doctors (
#     doctor_id TEXT PRIMARY KEY,
#     name TEXT NOT NULL,
#     specialist TEXT NOT NULL,
#     qualification TEXT,
#     experience_years INTEGER,
#     available_days TEXT,
#     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
# );
#
# doctor_id format: "D" + zero-padded number (D00001, D00002, etc.)
# specialist: Must match one of the 3 supported specialists
# available_days: Comma-separated (e.g., "Mon,Tue,Wed,Thu,Fri")
#
# Create indexes:
# - idx_doctors_specialist ON doctors(specialist)
# - idx_doctors_name ON doctors(name)
#
# SECTION 4: SLOTS TABLE
# ----------------------
# Create slots table with:
#
# CREATE TABLE slots (
#     slot_id TEXT PRIMARY KEY,
#     doctor_id TEXT NOT NULL,
#     appointment_date TEXT NOT NULL,
#     shift TEXT NOT NULL CHECK(shift IN ('morning', 'afternoon', 'evening')),
#     start_time TEXT NOT NULL,
#     end_time TEXT NOT NULL,
#     status TEXT DEFAULT 'available' CHECK(status IN ('available', 'booked', 'held', 'unavailable')),
#     held_until TIMESTAMP,
#     held_by_session TEXT,
#     booked_by_patient TEXT,
#     visit_type TEXT DEFAULT 'both' CHECK(visit_type IN ('in-person', 'video', 'both')),
#     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
#     FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id)
# );
#
# slot_id format: "S" + zero-padded number (S000001, S000002, etc.)
# appointment_date: YYYY-MM-DD format
# shift: 'morning' (9-12), 'afternoon' (12-17), 'evening' (17-20)
# start_time: HH:MM format (24-hour)
# end_time: HH:MM format (24-hour)
# status:
#   - 'available': Open for booking
#   - 'booked': Already booked
#   - 'held': Temporarily held during booking
#   - 'unavailable': Doctor not available
# held_until: Timestamp when hold expires
# held_by_session: Session ID holding the slot
# booked_by_patient: patient_id who booked
# visit_type: Which visit types allowed
#
# Create indexes:
# - idx_slots_doctor_date ON slots(doctor_id, appointment_date)
# - idx_slots_status ON slots(status)
# - idx_slots_date ON slots(appointment_date)
#
# SECTION 5: APPOINTMENTS TABLE
# -----------------------------
# Create appointments table with:
#
# CREATE TABLE appointments (
#     appointment_id TEXT PRIMARY KEY,
#     patient_id TEXT NOT NULL,
#     doctor_id TEXT NOT NULL,
#     slot_id TEXT NOT NULL,
#     specialist TEXT NOT NULL,
#     appointment_date TEXT NOT NULL,
#     start_time TEXT NOT NULL,
#     end_time TEXT NOT NULL,
#     visit_type TEXT NOT NULL,
#     status TEXT DEFAULT 'scheduled' CHECK(status IN ('scheduled', 'confirmed', 'cancelled', 'completed', 'no-show')),
#     created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
#     FOREIGN KEY (patient_id) REFERENCES patients(patient_id),
#     FOREIGN KEY (doctor_id) REFERENCES doctors(doctor_id),
#     FOREIGN KEY (slot_id) REFERENCES slots(slot_id)
# );
#
# appointment_id format: "APT" + zero-padded number (APT00001, APT00002, etc.)
# specialist: Redundant for easier queries (from doctor)
# status:
#   - 'scheduled': Booked, future date
#   - 'confirmed': Patient confirmed
#   - 'cancelled': Cancelled by patient/doctor
#   - 'completed': Visit completed
#   - 'no-show': Patient didn't show up
#
# Create indexes:
# - idx_appointments_patient ON appointments(patient_id)
# - idx_appointments_doctor ON appointments(doctor_id)
# - idx_appointments_date ON appointments(appointment_date)
# - idx_appointments_status ON appointments(status)
#
# SECTION 6: WAITLIST TABLE
# -------------------------
# Create waitlist table with:
#
# CREATE TABLE waitlist (
#     waitlist_id TEXT PRIMARY KEY,
#     patient_id TEXT NOT NULL,
#     specialist TEXT NOT NULL,
#     preferred_doctor_id TEXT,
#     added_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
#     status TEXT DEFAULT 'waiting' CHECK(status IN ('waiting', 'notified', 'booked', 'expired')),
#     notified_at TIMESTAMP,
#     FOREIGN KEY (patient_id) REFERENCES patients(patient_id),
#     FOREIGN KEY (preferred_doctor_id) REFERENCES doctors(doctor_id)
# );
#
# waitlist_id format: "W" + zero-padded number (W00001, W00002, etc.)
# status:
#   - 'waiting': On waitlist
#   - 'notified': Slot available, patient notified
#   - 'booked': Patient booked from waitlist
#   - 'expired': Notification expired
#
# Create indexes:
# - idx_waitlist_patient ON waitlist(patient_id)
# - idx_waitlist_specialist ON waitlist(specialist)
# - idx_waitlist_status ON waitlist(status)
#
# SECTION 7: CALL_SESSIONS TABLE (OPTIONAL)
# -----------------------------------------
# Create call_sessions table for tracking active calls:
#
# CREATE TABLE call_sessions (
#     session_id TEXT PRIMARY KEY,
#     call_id TEXT NOT NULL UNIQUE,
#     caller_number TEXT,
#     selected_language TEXT,
#     patient_id TEXT,
#     start_time TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
#     end_time TIMESTAMP,
#     status TEXT DEFAULT 'active' CHECK(status IN ('active', 'completed', 'abandoned')),
#     call_data TEXT  -- JSON string with temporary call data
# );
#
# session_id: UUID
# call_data: JSON string with menu states, collected data, etc.
#
# Create indexes:
# - idx_call_sessions_call_id ON call_sessions(call_id)
# - idx_call_sessions_status ON call_sessions(status)
#
# SECTION 8: DATABASE CONNECTION
# ------------------------------
# Create a function called get_database_connection() -> sqlite3.Connection:
#
# What it should do:
# - Create new SQLite connection
# - Enable foreign keys: PRAGMA foreign_keys = ON
# - Set timeout: connection.timeout = 30
# - Set journal mode: PRAGMA journal_mode = WAL
# - Return connection object
#
# Use context manager for automatic cleanup:
# with get_database_connection() as conn:
#     cursor = conn.cursor()
#     # ... database operations
#
# SECTION 9: DATABASE SCHEMA VERSION
# ----------------------------------
# Implement schema versioning:
#
# Create schema_version table:
# CREATE TABLE schema_version (
#     version INTEGER PRIMARY KEY,
#     applied_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
# );
#
# Function: get_schema_version() -> int
# - Returns current schema version
# - Returns 0 if table doesn't exist
#
# Function: set_schema_version(version: int) -> None
# - Sets current schema version
# - Used by: Migration scripts
#
# SECTION 10: DATABASE VALIDATION
# -------------------------------
# Implement validation functions:
#
# Function: validate_database() -> dict
# - Checks all tables exist
# - Checks all indexes exist
# - Checks foreign key integrity
# - Returns dict with validation results
# - Used by: Startup validation
#
# Function: repair_database() -> bool
# - Attempts to repair common issues
# - Rebuilds indexes
# - Vacuums database
# - Returns True if successful
# - Used by: Database maintenance
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - All tables must have primary keys
# - All foreign keys must be enforced
# - All indexes must be created
# - Database must be in WAL mode (for concurrency)
# - Schema must be versioned
#
# ERROR HANDLING:
# ---------------
# - Database file locked: Wait and retry (up to 3 times)
# - Table already exists: Continue (use IF NOT EXISTS)
# - Index already exists: Continue (use IF NOT EXISTS)
# - Foreign key violation: Log error, fail operation
# - Disk full: Log critical error, fail gracefully
#
# PERFORMANCE:
# ============
# - Use WAL mode for better concurrency
# - Create indexes on frequently queried columns
# - Use parameterized queries (prevent SQL injection)
# - Close connections promptly
# - Use transactions for multiple operations
#
# LOGGING:
# ========
# Log all database events:
# - "Database initialized at {path}"
# - "Table created: {table_name}"
# - "Index created: {index_name}"
# - "Database validation: {status}"
# - "Database connection opened/closed"
#
# TESTING CHECKLIST:
# ==================
# □ All tables created successfully
# □ All indexes created successfully
# □ Foreign keys enforced
# □ Database connection works
# □ Context manager works
# □ Schema versioning works
# □ Validation detects issues
# □ Repair fixes common issues
# □ WAL mode enabled
# □ Database file created at correct path
#
# INTEGRATION:
# ============
# - main.py calls initialize_database() on startup
# - patient_manager.py uses get_database_connection()
# - doctor_finder.py uses get_database_connection()
# - slot_manager.py uses get_database_connection()
# - All components use the same database
#
# DATABASE PATH:
# ==============
# Default: data/ivr_system.db
# Use absolute path from config
# Create directory if doesn't exist
#
# IMPORTANT NOTES:
# ================
# - Use IF NOT EXISTS for idempotent creation
# - Enable foreign keys on every connection
# - Use WAL mode for concurrent access
# - Close connections after use
# - Use parameterized queries (security)
# - Backup database before schema changes
