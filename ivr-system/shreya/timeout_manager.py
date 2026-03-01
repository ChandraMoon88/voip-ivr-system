# TIMEOUT_MANAGER.PY - IMPLEMENTATION INSTRUCTIONS
# ================================================================================
#
# PURPOSE:
# This file manages all timeout functionality throughout the IVR system:
# - 3-tier timeout system for each menu
# - Timeout warnings and retries
# - Timeout actions (retry, transfer, end call)
# - Timeout tracking and logging
#
# WHAT TO IMPLEMENT:
#
# SECTION 1: TIMEOUT MANAGER CLASS
# --------------------------------
# Create a class called TimeoutManager with:
#
# __init__(self, config, call_handler)
# - Store config reference
# - Store call_handler reference
# - Define timeout tiers from config:
#   - TIER_1_TIMEOUT: 5 seconds (first warning)
#   - TIER_2_TIMEOUT: 5 seconds (second warning)
#   - TIER_3_TIMEOUT: 5 seconds (final action)
#   - TOTAL_MENU_TIMEOUT: 15 seconds
# - Define timeout actions:
#   - TIER_1_ACTION: "warn" (play warning tone)
#   - TIER_2_ACTION: "warn_again" (play stronger warning)
#   - TIER_3_ACTION: "transfer_or_end" (transfer to operator or end)
# - Initialize active timeouts dict
#
# SECTION 2: TIMEOUT INITIATION
# -----------------------------
# Implement these methods:
#
# start_menu_timeout(self, call_session: CallSession, 
#                    menu_name: str) -> None
# - Starts timeout for a menu
# - Creates timeout state for call
# - Resets tier counter to 1
# - Starts TIER_1 timer
# - Logs "Timeout started for {menu_name}"
# - Used by: Every menu screen
#
# _start_tier_timer(self, call_session: CallSession, 
#                   tier: int) -> None
# - Starts timer for specific tier
# - Uses threading.Timer
# - Timer calls _on_tier_timeout() when expires
# - Stores timer reference in call_session
#
# _clear_all_timers(self, call_session: CallSession) -> None
# - Cancels all active timers for call
# - Removes timer references
# - Used by: When input received
#
# SECTION 3: TIMEOUT CANCELLATION
# -------------------------------
# Implement these methods:
#
# cancel_timeout(self, call_session: CallSession) -> None
# - Cancels active timeout
# - Called when user provides input
# - Clears tier counter
# - Logs "Timeout cancelled"
# - Used by: All input collection
#
# reset_timeout(self, call_session: CallSession, 
#               menu_name: str) -> None
# - Cancels current timeout
# - Starts fresh timeout
# - Used by: After invalid input retry
#
# SECTION 4: TIER HANDLING
# ------------------------
# Implement tier-specific methods:
#
# _on_tier_timeout(self, call_session: CallSession) -> None
# - Called when a tier timer expires
# - Gets current tier from call_session
# - Executes tier-specific action:
#   - Tier 1: Play warning tone
#   - Tier 2: Play stronger warning
#   - Tier 3: Execute final action
# - Increments tier counter
# - Starts next tier timer (if not tier 3)
#
# _execute_tier_1_action(self, call_session: CallSession) -> None
# - Plays gentle warning tone
# - Optional: "Please make a selection"
# - Logs "Tier 1 timeout warning"
# - Does NOT increment retry counter
#
# _execute_tier_2_action(self, call_session: CallSession) -> None
# - Plays stronger warning tone
# - Optional: "Time is running out"
# - Logs "Tier 2 timeout warning"
# - Increments retry counter
#
# _execute_tier_3_action(self, call_session: CallSession) -> str
# - Executes final action
# - Options:
#   - "transfer_to_operator"
#   - "end_call"
#   - "retry_menu" (go back to start)
# - Returns action taken
# - Logs "Tier 3 timeout action: {action}"
#
# SECTION 5: TIMEOUT ACTIONS
# --------------------------
# Implement action methods:
#
# transfer_to_operator(self, call_session: CallSession) -> None
# - Transfers call to operator
# - Plays "Transferring you..."
# - Initiates transfer via call_handler
# - Logs "Call transferred to operator"
#
# end_call_gracefully(self, call_session: CallSession,
#                     reason: str) -> None
# - Ends call politely
# - Plays "Thank you, goodbye"
# - Hangs up via call_handler
# - Logs "Call ended: {reason}"
#
# retry_menu(self, call_session: CallSession, 
#            menu_name: str) -> str
# - Restarts the menu from beginning
# - Plays menu prompt again
# - Returns menu_name to retry
# - Logs "Menu retried: {menu_name}"
#
# SECTION 6: TIMEOUT STATE TRACKING
# ---------------------------------
# Implement state tracking:
#
# get_timeout_state(self, call_session: CallSession) -> dict
# - Returns current timeout state
# - Includes:
#   - current_tier: int
#   - menu_name: str
#   - start_time: datetime
#   - total_timeouts: int
#   - action_taken: str or None
#
# set_timeout_state(self, call_session: CallSession,
#                   state: dict) -> None
# - Sets timeout state
# - Used by: IVR flow to customize behavior
#
# get_total_timeout_count(self, call_session: CallSession) -> int
# - Returns total number of timeouts in call
# - Used by: Deciding when to transfer
#
# SECTION 7: CUSTOM TIMEOUT CONFIGURATION
# ---------------------------------------
# Implement customization:
#
# set_custom_timeouts(self, call_session: CallSession,
#                     tier1: int, tier2: int, tier3: int) -> None
# - Sets custom timeout values for specific menu
# - Overrides config defaults
# - Used by: Menus that need more/less time
#
# set_custom_action(self, call_session: CallSession,
#                   tier3_action: str) -> None
# - Sets custom tier 3 action
# - Options: "transfer", "end", "retry"
# - Used by: Critical menus (always retry)
#
# disable_timeout(self, call_session: CallSession) -> None
# - Disables timeout for current menu
# - Used by: Waiting for external event
#
# enable_timeout(self, call_session: CallSession) -> None
# - Re-enables timeout after disable
# - Resets to default values
#
# SECTION 8: WARNING PROMPTS
# --------------------------
# Implement warning audio:
#
# play_timeout_warning(self, call_session: CallSession,
#                     tier: int) -> None
# - Plays appropriate warning for tier
# - Tier 1: Gentle beep
# - Tier 2: Double beep
# - Tier 3: Triple beep + message
# - Uses audio_player
#
# speak_timeout_message(self, call_session: CallSession,
#                       message: str) -> None
# - Speaks custom timeout message
# - Uses TTS
# - Used by: Context-specific warnings
#
# SECTION 9: TIMEOUT STATISTICS
# -----------------------------
# Implement tracking:
#
# get_timeout_statistics(self) -> dict
# - Returns timeout statistics
# - Includes:
#   - total_timeouts: int
#   - tier1_count: int
#   - tier2_count: int
#   - tier3_count: int
#   - transfers: int
#   - ended_calls: int
# - Used by: System monitoring
#
# log_timeout_event(self, call_session: CallSession,
#                   event_type: str, details: dict) -> None
# - Logs timeout event
# - event_type: "started", "tier1", "tier2", "tier3", "cancelled"
# - Used by: Call analytics
#
# SECTION 10: ADVANCED FEATURES
# -----------------------------
# Implement advanced timeout:
#
# progressive_timeout(self, call_session: CallSession,
#                     base_timeout: int, increment: int) -> None
# - Increases timeout with each retry
# - First timeout: base_timeout
# - Second timeout: base_timeout + increment
# - Used by: Giving more time on retries
#
# context_aware_timeout(self, call_session: CallSession,
#                       context: str) -> None
# - Adjusts timeout based on context
# - Elderly patient: longer timeout
# - Repeat caller: shorter timeout
# - Complex menu: longer timeout
# - Used by: Adaptive UX
#
# pause_timeout(self, call_session: CallSession) -> None
# - Pauses active timeout
# - Used by: During audio playback
#
# resume_timeout(self, call_session: CallSession) -> None
# - Resumes paused timeout
# - Adjusts for pause duration
#
# FUNCTIONAL REQUIREMENTS:
# ========================
# - Timers must be accurate (±100ms)
# - Timers must be cancellable
# - Multiple timers must not conflict
# - Timeout must not block call processing
# - All timeouts must be logged
#
# ERROR HANDLING:
# ---------------
# - Timer fails to start: Log error, use fallback
# - Timer doesn't fire: Check threading, log critical
# - Call ends during timeout: Cancel all timers
# - Audio playback fails: Continue with next action
#
# THREADING:
# ==========
# - Each timer runs in separate thread
# - Use threading.Timer for countdown
# - Use threading.Lock for state access
# - Timers must be daemon threads
#
# LOGGING:
# ========
# Log all timeout events:
# - "Timeout started: {menu_name}, tier={tier}"
# - "Tier 1 timeout: warning played"
# - "Tier 2 timeout: warning played"
# - "Tier 3 timeout: action={action}"
# - "Timeout cancelled: {menu_name}"
# - "Call ended due to timeout"
#
# TESTING CHECKLIST:
# ==================
# □ Tier 1 timeout fires correctly
# □ Tier 2 timeout fires correctly
# □ Tier 3 timeout fires correctly
# □ Timeout cancellation works
# □ Timeout reset works
# □ Custom timeouts work
# □ Warning prompts play correctly
# □ Transfer action works
# □ End call action works
# □ Retry action works
# □ Statistics tracked correctly
#
# INTEGRATION:
# ============
# - call_handler.py starts timeout for each menu
# - ivr_flow.py calls cancel_timeout on input
# - dtmf_collector.py cancels timeout on keypress
# - audio_player.py pauses timeout during playback
#
# TIMEOUT VALUES (DEFAULT):
# =========================
# Tier 1: 5 seconds (gentle warning)
# Tier 2: 5 seconds (stronger warning)
# Tier 3: 5 seconds (final action)
# Total: 15 seconds per menu
#
# TIER ACTIONS:
# =============
# Tier 1: Play warning tone, continue waiting
# Tier 2: Play warning tone again, increment retry count
# Tier 3: Take final action (transfer/end/retry)
#
# IMPORTANT NOTES:
# ================
# - Timers must be cancelled on call end
# - Don't create timers without cancelling old ones
# - Use daemon threads (don't block shutdown)
# - Log timer creation and cancellation
# - Handle timer exceptions gracefully
