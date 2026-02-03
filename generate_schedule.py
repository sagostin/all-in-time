#!/usr/bin/env python3
"""
Schedule Generator - Creates .ical files for training and language learning.

Just run it:
    python generate_schedule.py

Or use flags for automation:
    python generate_schedule.py --weeks 4 --progress normal --burnout tired
"""

import argparse
import json
import os
import sys
from datetime import datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional
import uuid


# ============================================================================
# SIMPLE TUI HELPERS
# ============================================================================

def clear_screen():
    os.system('clear' if os.name == 'posix' else 'cls')

def print_header(title: str):
    print(f"\n{'='*50}")
    print(f"  {title}")
    print(f"{'='*50}\n")

def ask_choice(prompt: str, options: List[tuple], default: int = 0) -> str:
    """Ask user to pick from numbered options. Returns the value."""
    print(f"\n{prompt}\n")
    for i, (value, label) in enumerate(options):
        marker = "→" if i == default else " "
        print(f"  {marker} [{i+1}] {label}")
    
    print(f"\n  Press Enter for default [{default+1}], or type number:")
    
    while True:
        try:
            choice = input("  > ").strip()
            if choice == "":
                return options[default][0]
            idx = int(choice) - 1
            if 0 <= idx < len(options):
                return options[idx][0]
            print(f"  Please enter 1-{len(options)}")
        except ValueError:
            print(f"  Please enter a number 1-{len(options)}")

def ask_number(prompt: str, default: int, min_val: int = 1, max_val: int = 52) -> int:
    """Ask for a number with default."""
    print(f"\n{prompt}")
    print(f"  Press Enter for default [{default}], or type number:")
    
    while True:
        try:
            choice = input("  > ").strip()
            if choice == "":
                return default
            val = int(choice)
            if min_val <= val <= max_val:
                return val
            print(f"  Please enter {min_val}-{max_val}")
        except ValueError:
            print(f"  Please enter a number")

def ask_confirm(prompt: str, default: bool = True) -> bool:
    """Simple yes/no confirmation."""
    default_str = "Y/n" if default else "y/N"
    print(f"\n{prompt} [{default_str}]")
    choice = input("  > ").strip().lower()
    if choice == "":
        return default
    return choice in ("y", "yes")


# ============================================================================
# PROGRESS STATE MANAGEMENT
# ============================================================================

PROGRESS_FILE = Path(__file__).parent / "progress.json"

DEFAULT_STATE = {
    "current_week": 1,
    "current_phase": 1,
    "training_confidence": "normal",
    "language_confidence": "normal",
    "last_generated": None,
    "total_weeks_completed": 0,
    "notes": "",
    "history": [],
}

PHASE_WEEKS = {
    1: (1, 6),
    2: (7, 12),
    3: (13, 20),
}

PHASE_NAMES = {
    1: "Foundation",
    2: "Capacity", 
    3: "Wilderness",
}

CONFIDENCE_LEVELS = {
    "struggling": {
        "description": "Not ready - repeat this level",
        "week_increment": 0,
        "intensity_adjust": 0.7,
    },
    "building": {
        "description": "Progressing but need more time",
        "week_increment": 1,
        "intensity_adjust": 0.85,
    },
    "normal": {
        "description": "On track - advance normally",
        "week_increment": 1,
        "intensity_adjust": 1.0,
    },
    "strong": {
        "description": "Crushing it - ready to push harder",
        "week_increment": 2,
        "intensity_adjust": 1.1,
    },
}

BURNOUT_LEVELS = {
    "normal": {
        "description": "Feeling good - full schedule",
        "training_multiplier": 1.0,
        "language_multiplier": 1.0,
        "skip_days": [],
        "reduce_intensity": False,
    },
    "tired": {
        "description": "Long week - reduced intensity",
        "training_multiplier": 0.7,
        "language_multiplier": 0.7,
        "skip_days": [],
        "reduce_intensity": True,
    },
    "recovery": {
        "description": "Need to recover - minimal schedule",
        "training_multiplier": 0.5,
        "language_multiplier": 0.5,
        "skip_days": [1, 4],
        "reduce_intensity": True,
    },
    "crisis": {
        "description": "Severe burnout - bare minimum",
        "training_multiplier": 0.3,
        "language_multiplier": 0.3,
        "skip_days": [0, 1, 3, 4],
        "reduce_intensity": True,
    },
}


def load_progress() -> dict:
    if PROGRESS_FILE.exists():
        try:
            with open(PROGRESS_FILE, "r") as f:
                state = json.load(f)
                return {**DEFAULT_STATE, **state}
        except json.JSONDecodeError:
            return DEFAULT_STATE.copy()
    return DEFAULT_STATE.copy()


def save_progress(state: dict):
    with open(PROGRESS_FILE, "w") as f:
        json.dump(state, f, indent=2, default=str)


def get_phase_for_week(week: int) -> int:
    for phase, (start, end) in PHASE_WEEKS.items():
        if start <= week <= end:
            return phase
    return 3


def update_progress(state: dict, confidence: str, weeks_generated: int) -> dict:
    conf = CONFIDENCE_LEVELS.get(confidence, CONFIDENCE_LEVELS["normal"])
    
    state["history"].append({
        "date": datetime.now().isoformat(),
        "week": state["current_week"],
        "phase": state["current_phase"],
        "confidence": confidence,
        "weeks_generated": weeks_generated,
    })
    
    new_week = state["current_week"] + (weeks_generated * conf["week_increment"])
    if new_week > 20:
        new_week = 20
    
    state["current_week"] = new_week
    state["current_phase"] = get_phase_for_week(new_week)
    state["training_confidence"] = confidence
    state["total_weeks_completed"] += weeks_generated
    state["last_generated"] = datetime.now().isoformat()
    
    return state


def show_status(state: dict):
    print_header("📊 Your Progress")
    
    phase_name = PHASE_NAMES.get(state['current_phase'], 'Unknown')
    print(f"  Week:      {state['current_week']} / 20")
    print(f"  Phase:     {state['current_phase']} ({phase_name})")
    print(f"  Total:     {state['total_weeks_completed']} weeks completed")
    
    if state['last_generated']:
        print(f"  Last run:  {state['last_generated'][:10]}")
    
    # Progress bar
    phase_start, phase_end = PHASE_WEEKS[state['current_phase']]
    phase_progress = (state['current_week'] - phase_start) / (phase_end - phase_start + 1)
    bar_length = 20
    filled = int(bar_length * phase_progress)
    bar = "█" * filled + "░" * (bar_length - filled)
    print(f"\n  Phase progress: [{bar}] {int(phase_progress*100)}%")
    
    # What's appropriate
    print(f"\n  📋 What's appropriate now:")
    if state['current_week'] <= 6:
        print("     • Mobility and movement patterns")
        print("     • Build the habit before intensity")
    elif state['current_week'] <= 12:
        print("     • Strength training is now appropriate")
        print("     • Start rucking with light loads")
    else:
        print("     • Plyometrics and power work")
        print("     • Heavy rucks and wilderness simulation")


# ============================================================================
# INTERACTIVE MODE
# ============================================================================

def interactive_mode():
    """Run the interactive TUI."""
    clear_screen()
    
    state = load_progress()
    
    print_header("📅 Schedule Generator")
    
    # Show current status
    phase_name = PHASE_NAMES.get(state['current_phase'], 'Unknown')
    print(f"  Current position: Week {state['current_week']} | Phase {state['current_phase']} ({phase_name})")
    print(f"  Total completed:  {state['total_weeks_completed']} weeks")
    
    # Main menu
    action = ask_choice(
        "What would you like to do?",
        [
            ("generate", "📅 Generate next schedule"),
            ("status", "📊 View detailed status"),
            ("reset", "🔄 Reset to Week 1"),
            ("quit", "👋 Exit"),
        ],
        default=0
    )
    
    if action == "quit":
        print("\n  Goodbye! 👋\n")
        return
    
    if action == "status":
        show_status(state)
        input("\n  Press Enter to continue...")
        interactive_mode()
        return
    
    if action == "reset":
        if ask_confirm("Reset all progress to Week 1?", default=False):
            state = DEFAULT_STATE.copy()
            save_progress(state)
            print("\n  ✅ Progress reset!")
        input("\n  Press Enter to continue...")
        interactive_mode()
        return
    
    # Generate schedule flow
    clear_screen()
    print_header("📅 Generate Schedule")
    
    # How many weeks?
    weeks = ask_number("How many weeks to generate?", default=4, min_val=1, max_val=12)
    
    # How's your energy/burnout?
    burnout = ask_choice(
        "How are you feeling? (energy/burnout level)",
        [
            ("normal", "😊 Good - full schedule"),
            ("tired", "😓 Tired - reduce intensity"),
            ("recovery", "😴 Need recovery - minimal"),
            ("crisis", "🆘 Severe burnout - bare minimum"),
        ],
        default=0
    )
    
    # How did last block go? (if not first time)
    if state['total_weeks_completed'] > 0:
        progress = ask_choice(
            "How did the last training block go?",
            [
                ("normal", "✅ Good - ready to advance"),
                ("strong", "💪 Crushing it - push harder"),
                ("building", "📈 Progressing but need more time"),
                ("struggling", "😰 Struggling - repeat this level"),
            ],
            default=0
        )
        state = update_progress(state, progress, weeks)
        save_progress(state)
    
    # What to include?
    include_training = ask_confirm("Include training?", default=True)
    include_languages = ask_confirm("Include languages?", default=True)
    
    # Generate
    clear_screen()
    print_header("⚙️ Generating Schedule")
    
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    start_date = today + timedelta(days=1)
    end_date = start_date + timedelta(weeks=weeks) - timedelta(days=1)
    
    print(f"  Date range: {start_date.strftime('%Y-%m-%d')} to {end_date.strftime('%Y-%m-%d')}")
    print(f"  Week {state['current_week']} | Phase {state['current_phase']} ({PHASE_NAMES[state['current_phase']]})")
    print(f"  Burnout level: {burnout}")
    print(f"  Training: {'Yes' if include_training else 'No'}")
    print(f"  Languages: {'Yes' if include_languages else 'No'}")
    
    events = generate_events(
        start_date=start_date,
        end_date=end_date,
        include_training=include_training,
        include_languages=include_languages,
        state=state,
        burnout=burnout,
    )
    
    calendar = create_calendar(events)
    
    output_file = f"schedule_week{state['current_week']}_{start_date.strftime('%Y%m%d')}.ics"
    with open(output_file, "w") as f:
        f.write(calendar)
    
    # Update state
    state["last_generated"] = datetime.now().isoformat()
    save_progress(state)
    
    print(f"\n  ✅ Generated {len(events)} events!")
    print(f"  📁 Saved to: {output_file}")
    print(f"\n  💡 Import this file into your calendar app.")
    
    if ask_confirm("\nGenerate another schedule?", default=False):
        interactive_mode()
    else:
        print("\n  Goodbye! 👋\n")


# ============================================================================
# DETAILED TRAINING CONTENT
# ============================================================================

TRAINING_DETAILS = {
    "Movement Flow": {
        "description": "Tai Chi-inspired flowing movement practice",
        "phases": [1, 2, 3],
        "notes": """WARM-UP (5 min):
• Standing meditation - feet shoulder width, breathe into belly
• Joint circles: ankles, knees, hips, spine, shoulders, neck

MAIN FLOW (15-20 min):
• Cat-Cow waves: 10 slow cycles
• Deep squat hold: 2-3 min accumulated
• Hip openers: 90/90 position, 30 sec each side
• Thoracic rotations: 8 each side

COOL-DOWN:
• Shake out limbs
• 5 deep breaths

FOCUS: Move slowly. Breath leads movement. Quality over speed.""",
    },
    "Flexibility Session": {
        "description": "Joint mobility and ROM restoration",
        "phases": [1, 2, 3],
        "notes": """SEQUENCE:
• Hip flexor stretch: 90 sec each side
• Pigeon pose: 60 sec each side
• Deep squat: 3 min total (break as needed)
• Thoracic extensions: 10 reps over foam roller
• Shoulder dislocates with band: 15 reps
• Lying spinal twist: 60 sec each side

FOCUS: Breathe into tight spots. No forcing. Relaxation = access.""",
    },
    "Strength A": {
        "description": "Lower body + carries focus",
        "phases": [2, 3],
        "notes": """WARM-UP:
• Joint circles, deep squat breathing (5 min)

MAIN WORK:
1. Goblet Squat: 3x12 (tempo 3-1-1)
2. Romanian Deadlift: 3x10
3. Walking Lunges: 3x8 each leg
4. Farmer Carry: 3x40m (heavy as manageable)
5. Hip Bridge: 3x15, 5 sec hold at top

REST: 90 sec between sets

COOL-DOWN:
• 90/90 hip stretch, 1 min each
• Deep breathing

FOCUS: Carries are priority. Build grip and loaded capacity.""",
    },
    "Strength B": {
        "description": "Upper body + core integration",
        "phases": [2, 3],
        "notes": """WARM-UP:
• Arm circles, cat-cow, thread the needle (5 min)

MAIN WORK:
1. Push-ups: 3x max (good form)
2. Inverted Rows: 3x10-12
3. Overhead Press: 3x10 (KB or DB)
4. Bear Crawl: 3x20 steps
5. Dead Bug: 3x8 each side, slow

REST: 90 sec between sets

COOL-DOWN:
• Doorway chest stretch
• Child's pose with lat stretch

FOCUS: Core bracing on all movements. Push-up quality matters.""",
    },
    "Conditioning": {
        "description": "Work capacity and aerobic development",
        "phases": [2, 3],
        "notes": """OPTIONS (choose one):

A) CIRCUIT (3 rounds):
• Squat x 10
• Push-up x 8
• Reverse lunge x 8 each
• Plank 30 sec
• Jumping jack x 20
REST: 2 min between rounds

B) RUCK (preferred):
• Load: 25-35 lbs
• Duration: 30-45 min
• Pace: Conversational
• Terrain: Hills if possible

C) INTERVALS:
• 30 sec work / 30 sec rest
• Movements: Burpees, mountain climbers, squat jumps
• Duration: 15-20 min

FOCUS: Sustainable effort. Build capacity, don't destroy yourself.""",
    },
    "Ruck": {
        "description": "Loaded walking for wilderness capacity",
        "phases": [2, 3],
        "notes": """SETUP:
• Pack: 30-40 lbs (adjust to current level)
• Footwear: Boots you'd use in wilderness
• Water: Bring 1L minimum

EXECUTION:
• Pace: 3-3.5 mph (conversational)
• Terrain: Varied if possible (hills, trails)
• Posture: Upright, hips under shoulders
• Breathing: Nasal if possible

DURING:
• Use for language podcast listening
• Notice foot/hip mechanics
• Adjust pack if hot spots develop

POST:
• Stretch hip flexors
• Foam roll feet and calves
• Note distance/time/weight for progression

FOCUS: This is your primary conditioning. Build toward 10+ miles with 45 lbs.""",
    },
    "Long Ruck": {
        "description": "Extended loaded effort - wilderness simulation",
        "phases": [2, 3],
        "notes": """TARGET: 2-3 hours, 40-50 lbs

PREP:
• Breakfast 2 hrs before
• Pack water (2L), snacks, layers
• Plan route with varied terrain

EXECUTION:
• Start easy (first 20 min is warm-up)
• Maintain steady pace throughout
• Practice eating/drinking on the move
• Language podcasts: 60-90 min input!

CHECKPOINTS:
• 30 min: How do feet feel?
• 60 min: Adjust anything needed
• 90 min: Mental check - this is training

POST:
• Full stretch: hip flexors, quads, calves
• Protein within 1 hour
• Note total time, weight, terrain

FOCUS: Build toward all-day capacity. This transfers directly to wilderness.""",
    },
    "Power + Strength": {
        "description": "Complex method: strength + plyometric pairing",
        "phases": [3],
        "notes": """WARM-UP:
• Joint circles, squat jumps 50% effort (8 min)

MAIN WORK (complex pairs):
1a. Goblet Squat: 3x8 (heavy)
1b. Box Jump: 3x5 (explosive, step down)
REST 2 min between pairs

2a. Split Squat: 3x6 each
2b. Split Jump: 3x4 each
REST 2 min between pairs

3a. Push-up: 3x8
3b. Clap Push-up: 3x3 (or explosive push)
REST 2 min between pairs

COOL-DOWN:
• Walking, shake out
• Light stretching

FOCUS: Strength exercise potentiates the jump. Full recovery between sets.""",
    },
    "Plyometric Session": {
        "description": "Explosive power development - Shock Method",
        "phases": [3],
        "notes": """⚠️ PREREQUISITE: Complete Phase 2 first.

WARM-UP (essential - 10 min):
• Jump rope or jog
• Ankle bounces: 2x20
• Squat jumps 50%: 2x5

MAIN WORK:
1. Depth Drop: 3x5 (step off 12-18" box, absorb landing)
2. Depth Jump: 3x5 (step off, immediately rebound)
3. Broad Jump: 3x5 (stick landing, then continuous)
4. Lateral Bound: 3x6 each direction
5. Single-Leg Hop: 2x5 each

REST: 2-3 min between sets (full CNS recovery)

FOCUS: Quality over quantity. Stop if form degrades.""",
    },
    "Movement + Flexibility": {
        "description": "Active recovery combining flow and stretching",
        "phases": [1, 2, 3],
        "notes": """SEQUENCE (continuous flow):
• Sun salutation: 5 slow rounds (10 min)
• Deep squat breathing: 2 min
• Hip flow: 90/90 transitions, 10 reps
• Cat-cow: 10 cycles
• Lying spinal twist: 60 sec each
• Pigeon: 90 sec each side
• Standing forward fold: 60 sec

OPTIONAL:
• Foam rolling: quads, IT band, lats (5 min)
• Breathing practice: 4-7-8 pattern (5 cycles)

FOCUS: This is recovery. Move slowly. Restore the system.""",
    },
    "Walking": {
        "description": "Easy movement for recovery and base building",
        "phases": [1, 2, 3],
        "notes": """EXECUTION:
• Duration: 30-45 min
• Pace: Easy, conversational
• Terrain: Varied if possible

OPTIONAL:
• Language podcast during walk
• Barefoot section on grass (5 min)
• Nasal breathing only challenge

FOCUS: Movement as reset. Don't force pace.""",
    },
    "Long Walk": {
        "description": "Extended easy effort for aerobic base",
        "phases": [1, 2],
        "notes": """EXECUTION:
• Duration: 60-90 min
• Pace: Easy but purposeful
• Terrain: Mix of flat and hills

DURING:
• Language podcasts
• Notice breath, posture, foot strike

FOCUS: Build the aerobic engine.""",
    },
    "Light Walk": {
        "description": "Recovery movement only",
        "phases": [1, 2, 3],
        "notes": """EXECUTION:
• Duration: 15-20 min
• Pace: Very easy
• Purpose: Movement without stress

FOR BURNOUT RECOVERY. Do not push.""",
    },
    "Wilderness Simulation": {
        "description": "Extended effort simulating wilderness demands",
        "phases": [3],
        "notes": """TARGET: 3-4 hours total

COMPONENTS:
• Long ruck: 2-2.5 hrs (45+ lbs, varied terrain)
• Carry practice: Drag heavy object 50m x 3
• Obstacle navigation: Natural obstacles
• Position holds: Squat, kneel, prone

SIMULATE:
• Variable nutrition (eat while moving)
• Temperature exposure
• Decision making while fatigued

FOCUS: This is the test. Everything builds to this.""",
    },
}


# ============================================================================
# LANGUAGE CONTENT
# ============================================================================

LANGUAGE_DETAILS = {
    "Mandarin Study": {
        "description": "Active Mandarin practice session",
        "notes": """SESSION STRUCTURE:

1. ANKI REVIEWS (10-15 min)
   • Clear all due cards first
   • Be honest with difficulty ratings

2. NEW MATERIAL (15-20 min) - rotate:
   • HelloChinese lesson, OR
   • Du Chinese reading, OR
   • Character practice (Skritter/Heisig method)

3. LISTENING/READING (10 min)
   • Comprehensible input at your level

RESOURCES:
• HelloChinese, Du Chinese, Mandarin Companion

FOCUS: Tones first. Characters come with exposure.""",
    },
    "Mandarin Anki": {
        "description": "Quick Mandarin review session",
        "notes": """QUICK SESSION:
• Clear all due Mandarin cards
• Add 5-10 new cards if time allows
• Focus on tone retention

If pile > 100 cards: pause new cards, focus on reviews only.""",
    },
    "Russian Study": {
        "description": "Active Russian practice session",
        "notes": """SESSION STRUCTURE:

1. ANKI REVIEWS (10 min)
   • Focus on case endings

2. GRAMMAR FOCUS (10-15 min):
   • Cases: Nom → Acc → Gen → Dat → Inst → Prep
   • Verb aspect: imperfective vs perfective

3. COMPREHENSIBLE INPUT (10 min)
   • Comprehensible Russian (YouTube)
   • Russian with Max

FOCUS: Cases come through exposure, not drilling.""",
    },
    "Portuguese Practice": {
        "description": "Portuguese conversation and input",
        "notes": """SESSION STRUCTURE:

1. LISTENING (10 min)
   • Podcast or Brazilian music

2. SPEAKING PRACTICE (10 min)
   • Shadow audio
   • Self-talk (narrate actions)

LEVERAGE YOUR FRENCH:
• 75% vocabulary overlap
• Grammar structures similar

FOCUS: Your "easy" language. Build confidence here.""",
    },
    "Language Maintenance": {
        "description": "Light review and catch-up",
        "notes": """MAINTENANCE:
• ANKI (all languages): 15-20 min
• Light input: Music, familiar content

FOR BURNOUT:
• Skip new material
• Passive input only
• No guilt about missed days

FOCUS: Maintain the habit.""",
    },
    "Commute: Russian Podcast": {
        "description": "Russian audio input during commute",
        "notes": """PODCAST OPTIONS:
• Russian Made Easy (beginner)
• Slow Russian
• Russian with Max

Let it wash over you. Notice patterns.""",
    },
    "Commute: Mandarin Podcast": {
        "description": "Mandarin audio input during commute",
        "notes": """PODCAST OPTIONS:
• Mandarin Corner
• ChinesePod
• Talk To Me In Chinese

THIS IS INPUT TIME. Cumulative, powerful, free.""",
    },
    "Commute: Portuguese": {
        "description": "Portuguese audio during commute",
        "notes": """PODCAST OPTIONS:
• Language Transfer Portuguese
• Português com Carla
• Brazilian music

Enjoy this one. It's the most accessible.""",
    },
}


# ============================================================================
# SCHEDULE GENERATION
# ============================================================================

def get_training_schedule(phase: int = 1, week: int = 1, burnout: str = "normal", confidence: str = "normal") -> dict:
    burnout_config = BURNOUT_LEVELS.get(burnout, BURNOUT_LEVELS["normal"])
    conf_config = CONFIDENCE_LEVELS.get(confidence, CONFIDENCE_LEVELS["normal"])
    
    multiplier = burnout_config["training_multiplier"] * conf_config["intensity_adjust"]
    skip_days = burnout_config["skip_days"]
    reduce_intensity = burnout_config["reduce_intensity"]
    
    base_schedules = {
        1: {
            0: [("Movement Flow", 30)],
            1: [("Flexibility Session", 30)],
            2: [("Movement Flow", 30)],
            3: [("Walking", 40)],
            4: [("Flexibility Session", 30)],
            5: [("Long Walk", 60)],
            6: [],
        },
        2: {
            0: [("Strength A", 50)],
            1: [("Conditioning", 35)],
            2: [("Movement Flow", 30)],
            3: [("Strength B", 45)],
            4: [("Ruck", 50)],
            5: [("Long Ruck", 90)],
            6: [],
        },
        3: {
            0: [("Power + Strength", 55)],
            1: [("Conditioning", 45)],
            2: [("Movement + Flexibility", 30)],
            3: [("Plyometric Session", 45)],
            4: [("Conditioning", 40)],
            5: [("Wilderness Simulation", 150)],
            6: [],
        },
    }
    
    schedule = base_schedules.get(phase, base_schedules[1])
    
    modified_schedule = {}
    for day, sessions in schedule.items():
        if day in skip_days:
            if reduce_intensity and sessions:
                modified_schedule[day] = [("Light Walk", 20)]
            else:
                modified_schedule[day] = []
        else:
            modified_sessions = []
            for name, duration in sessions:
                new_duration = max(15, int(duration * multiplier))
                if reduce_intensity:
                    name = f"{name} (Light)"
                modified_sessions.append((name, new_duration))
            modified_schedule[day] = modified_sessions
    
    return modified_schedule


def get_language_schedule(burnout: str = "normal", confidence: str = "normal") -> dict:
    burnout_config = BURNOUT_LEVELS.get(burnout, BURNOUT_LEVELS["normal"])
    conf_config = CONFIDENCE_LEVELS.get(confidence, CONFIDENCE_LEVELS["normal"])
    
    multiplier = burnout_config["language_multiplier"] * conf_config["intensity_adjust"]
    skip_days = burnout_config["skip_days"]
    
    base_schedule = {
        0: [
            ("Commute: Russian Podcast", 30, True),
            ("Mandarin Study", 45, False),
        ],
        1: [
            ("Commute: Portuguese", 30, True),
            ("Mandarin Anki", 15, False),
        ],
        2: [
            ("Commute: Russian Podcast", 30, True),
            ("Mandarin Study", 45, False),
            ("Russian Study", 20, False),
        ],
        3: [
            ("Commute: Mandarin Podcast", 30, True),
            ("Mandarin Study", 30, False),
            ("Russian Study", 25, False),
        ],
        4: [
            ("Commute: Portuguese", 30, True),
            ("Mandarin Anki", 15, False),
        ],
        5: [
            ("Mandarin Study", 60, False),
            ("Russian Study", 30, False),
            ("Portuguese Practice", 20, False),
        ],
        6: [
            ("Language Maintenance", 30, False),
        ],
    }
    
    modified_schedule = {}
    for day, sessions in base_schedule.items():
        if day in skip_days:
            modified_schedule[day] = [s for s in sessions if s[2]]
        else:
            modified_sessions = []
            for session in sessions:
                name, duration, is_commute = session
                if is_commute:
                    modified_sessions.append(session)
                else:
                    new_duration = max(10, int(duration * multiplier))
                    modified_sessions.append((name, new_duration, is_commute))
            modified_schedule[day] = modified_sessions
    
    return modified_schedule


def generate_uid() -> str:
    return str(uuid.uuid4())


def format_datetime(dt: datetime) -> str:
    return dt.strftime("%Y%m%dT%H%M%S")


def escape_text(text: str) -> str:
    return text.replace("\n", "\\n").replace(",", "\\,").replace(";", "\\;")


def create_event(
    summary: str,
    start: datetime,
    end: datetime,
    description: str = "",
    categories: List[str] = None,
    notes: str = "",
) -> str:
    categories = categories or []
    
    full_desc = description
    if notes:
        full_desc = f"{description}\\n\\n--- FOCUS ---\\n{notes}"
    
    desc_escaped = escape_text(full_desc)
    
    lines = [
        "BEGIN:VEVENT",
        f"UID:{generate_uid()}",
        f"DTSTAMP:{format_datetime(datetime.now())}",
        f"DTSTART:{format_datetime(start)}",
        f"DTEND:{format_datetime(end)}",
        f"SUMMARY:{summary}",
        f"DESCRIPTION:{desc_escaped}",
        f"CATEGORIES:{','.join(categories)}",
        "END:VEVENT",
    ]
    return "\n".join(lines)


def generate_events(
    start_date: datetime,
    end_date: datetime,
    include_training: bool = True,
    include_languages: bool = True,
    state: dict = None,
    burnout: str = "normal",
    training_time: str = "06:30",
    language_evening_time: str = "19:30",
    commute_morning: str = "07:45",
    commute_evening: str = "17:00",
) -> List[str]:
    events = []
    current_date = start_date
    
    phase = state.get("current_phase", 1) if state else 1
    week = state.get("current_week", 1) if state else 1
    confidence = state.get("training_confidence", "normal") if state else "normal"
    
    training_schedule = get_training_schedule(phase, week, burnout, confidence)
    language_schedule = get_language_schedule(burnout, confidence)
    
    train_hour, train_min = map(int, training_time.split(":"))
    lang_hour, lang_min = map(int, language_evening_time.split(":"))
    comm_pm_hour, comm_pm_min = map(int, commute_evening.split(":"))
    
    while current_date <= end_date:
        weekday = current_date.weekday()
        
        if include_training:
            training_sessions = training_schedule.get(weekday, [])
            current_train_time = current_date.replace(hour=train_hour, minute=train_min)
            
            for session_name, duration in training_sessions:
                end_time = current_train_time + timedelta(minutes=duration)
                
                base_name = session_name.replace(" (Light)", "")
                details = TRAINING_DETAILS.get(base_name, {})
                description = details.get("description", session_name)
                notes = details.get("notes", "")
                
                week_note = f"📅 Week {week} | Phase {phase}\\n\\n"
                
                if "(Light)" in session_name:
                    notes = "⚠️ REDUCED INTENSITY\\n\\n" + notes
                
                events.append(create_event(
                    f"🏋️ {session_name}",
                    current_train_time,
                    end_time,
                    description,
                    categories=["Training", "Physical"],
                    notes=week_note + notes,
                ))
                current_train_time = end_time + timedelta(minutes=10)
        
        if include_languages:
            language_sessions = language_schedule.get(weekday, [])
            current_lang_time = current_date.replace(hour=lang_hour, minute=lang_min)
            
            for session in language_sessions:
                session_name, duration, is_commute = session
                
                if is_commute:
                    start_time = current_date.replace(hour=comm_pm_hour, minute=comm_pm_min)
                    end_time = start_time + timedelta(minutes=duration)
                else:
                    start_time = current_lang_time
                    end_time = current_lang_time + timedelta(minutes=duration)
                    current_lang_time = end_time + timedelta(minutes=5)
                
                details = LANGUAGE_DETAILS.get(session_name, {})
                description = details.get("description", session_name)
                notes = details.get("notes", "")
                
                if "mandarin" in session_name.lower():
                    emoji = "🇨🇳"
                    cat = "Mandarin"
                elif "russian" in session_name.lower():
                    emoji = "🇷🇺"
                    cat = "Russian"
                elif "portuguese" in session_name.lower():
                    emoji = "🇧🇷"
                    cat = "Portuguese"
                else:
                    emoji = "📚"
                    cat = "Languages"
                
                events.append(create_event(
                    f"{emoji} {session_name}",
                    start_time,
                    end_time,
                    description,
                    categories=["Languages", cat],
                    notes=notes,
                ))
        
        current_date += timedelta(days=1)
    
    return events


def create_calendar(events: List[str], calendar_name: str = "Training & Languages") -> str:
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Schedule Generator//EN",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{calendar_name}",
        "X-WR-TIMEZONE:America/Vancouver",
    ]
    
    for event in events:
        lines.append(event)
    
    lines.append("END:VCALENDAR")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="Generate .ical file with progress tracking")
    
    parser.add_argument("--weeks", type=int, help="Number of weeks")
    parser.add_argument("--burnout", type=str, choices=["normal", "tired", "recovery", "crisis"])
    parser.add_argument("--progress", type=str, choices=["struggling", "building", "normal", "strong"])
    parser.add_argument("--training-only", action="store_true")
    parser.add_argument("--languages-only", action="store_true")
    parser.add_argument("--status", action="store_true")
    parser.add_argument("--reset", action="store_true")
    parser.add_argument("-o", "--output", type=str)
    
    args = parser.parse_args()
    
    # If no args, run interactive mode
    if len(sys.argv) == 1:
        interactive_mode()
        return
    
    # Status command
    if args.status:
        state = load_progress()
        show_status(state)
        return
    
    # Reset command
    if args.reset:
        state = DEFAULT_STATE.copy()
        save_progress(state)
        print("✅ Progress reset to Week 1, Phase 1")
        return
    
    # Non-interactive generation
    state = load_progress()
    weeks = args.weeks or 4
    burnout = args.burnout or "normal"
    
    if args.progress:
        state = update_progress(state, args.progress, weeks)
        save_progress(state)
    
    today = datetime.now().replace(hour=0, minute=0, second=0, microsecond=0)
    start_date = today + timedelta(days=1)
    end_date = start_date + timedelta(weeks=weeks) - timedelta(days=1)
    
    include_training = not args.languages_only
    include_languages = not args.training_only
    
    events = generate_events(
        start_date=start_date,
        end_date=end_date,
        include_training=include_training,
        include_languages=include_languages,
        state=state,
        burnout=burnout,
    )
    
    calendar = create_calendar(events)
    
    output_file = args.output or f"schedule_week{state['current_week']}_{start_date.strftime('%Y%m%d')}.ics"
    with open(output_file, "w") as f:
        f.write(calendar)
    
    print(f"✅ Generated {len(events)} events → {output_file}")


if __name__ == "__main__":
    main()
