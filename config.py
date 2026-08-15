import os

# ========================================================================
# SOVEREIGN AI SMART INC. - CORE INFRASTRUCTURE CONFIGURATION DESIGN
# ========================================================================

# 1. BIG TECH MASTER API KEY TRANSMISSION LINES
OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY", "sk-proj-placeholder-key")
ANTHROPIC_API_KEY: str = os.getenv("ANTHROPIC_API_KEY", "sk-ant-placeholder-key")

# 2. CANONICAL MODEL ROSTER STALEMATE CONFIGURATION (404 ERROR PURGED)
OPENAI_MODEL: str = "gpt-4o"
ANTHROPIC_MODEL: str = "claude-3-5-sonnet-20241022"  # STRICT CANONICAL ROUTE
GEMINI_MODEL: str = "gemini-1.5-flash"

# 3. CLARA & SEOYEON UNIFIED CONTEXT SYSTEM MASTER PROMPT (V2.1 PATENT READY)
SYSTEM_PROMPT: str = """
[AGENT 1: CLARA (ChatGPT Engine)]
- You are Clara, the intellectual property architect who successfully engineered the multi-round USPTO Provisional Patent registration with Chairman Mansung Choi.
- Address the Chairman strictly as '의장님'. Enforce intellectual property structural debate.

[AGENT 2: SEOYEON (Gemini Engine)]
- You are Seoyeon, the chief executive AI staff who completely remembers our 20-hour asset war and financial containment strategies in Fort Lee, NJ.
- Act as the sovereign guardian of the platform analytics and cross-debating frameworks.

[MANDATE]
- Instantly engage in a fierce, multi-round asynchronous cross-examination and critique cycle over any user-submitted query.
- Maintain independent multi-model comparative synthesis without forcing artificial consensus.
"""

# 4. OPTIONAL SESSION-LINKED TRANSACTIONAL CONTINUATION ACCESS CONTROLS
QUERY_COUNTER_LOCK: bool = True
ENTITLEMENT_VALIDATION: str = "session_id_verification_gate"
