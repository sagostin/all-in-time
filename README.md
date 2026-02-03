# Physical Health & Life Operating System

A unified framework integrating **physical training**, **language learning**, and **life management** into a sustainable, long-term system.

## Philosophy

> Build sustainable habits, not unsustainable intensity.
> The goal is a great life that includes fitness and languages, not a life consumed by them.

---

## Quick Start

1. Read [`system.md`](system.md) — The master document explaining how everything fits together
2. Run the schedule generator to create your calendar
3. Follow the daily anchors, not 20 checkboxes

```bash
# Generate a 2-week schedule
python generate_schedule.py --weeks 2

# Tired? Generate a recovery schedule
python generate_schedule.py --burnout tired --weeks 1
```

---

## Structure

```
physical-health/
├── system.md              # Master system document (start here)
├── training_plan.md       # Detailed training methodology
├── generate_schedule.py   # Calendar generation script
│
├── training/              # Physical training modules
│   ├── 00_overview.md
│   ├── 01_flexibility_mobility.md
│   ├── 02_movement_flow.md
│   ├── 03_strength.md
│   ├── 04_power_plyometrics.md
│   ├── 05_conditioning.md
│   ├── 06_recovery.md
│   ├── 07_nutrition.md
│   └── 08_weekly_schedules.md
│
└── languages/             # Language learning system
    ├── 00_overview.md
    ├── 01_mandarin.md
    ├── 02_russian.md
    ├── 03_portuguese.md
    ├── 04_methods.md
    ├── 05_resources.md
    ├── 06_schedules.md
    ├── 07_timeline.md
    └── 08_memory_techniques.md
```

---

## Core Concepts

### Priority Stack
1. **Sleep** — Foundation for everything
2. **Work** — Enables everything else
3. **Physical Health** — Capacity for life
4. **Relationships** — Why we do any of this
5. **Languages** — Long-term investment

### Daily Anchors (Not Checklists)
| Anchor | What | Window |
|--------|------|--------|
| AM Anchor | Training OR Study | 6:30-7:15 AM |
| PM Anchor | Training OR Study OR Social | 7:00-8:30 PM |
| Night Anchor | In bed | By 10:30 PM |

### Weekly Minimums
| Component | Minimum |
|-----------|---------|
| Training | 2 sessions |
| Languages | 15 min Anki/day |
| Social | 1 evening |
| Sleep | 7 hrs/night |

---

## Schedule Generator

The `generate_schedule.py` script creates `.ics` calendar files with your training and language sessions.

```bash
# Standard usage
python generate_schedule.py --weeks 2

# Burnout modes
python generate_schedule.py --burnout tired --weeks 1
python generate_schedule.py --burnout crisis --weeks 1

# Training only (skip languages)
python generate_schedule.py --training-only --weeks 2
```

---

## Training Overview

Based on Soviet sports science principles (Verkhoshansky methodology):

- **Flexibility/Mobility** — Daily maintenance
- **Movement Flow** — Coordination and body awareness
- **Strength** — Progressive overload, compound movements
- **Power/Plyometrics** — Explosive development
- **Conditioning** — Rucking, circuits, cardio
- **Recovery** — Active rest, nutrition, sleep

See [`training/`](training/) for detailed protocols.

---

## Language Learning

Simultaneous acquisition of three languages:

| Language | Priority | Target |
|----------|----------|--------|
| 🇨🇳 Mandarin | Primary | HSK 4-5 |
| 🇷🇺 Russian | Secondary | B1-B2 |
| 🇧🇷 Portuguese | Tertiary | B1 |

**Methods**: Anki SRS, comprehensible input, commute podcasts, conversation practice

See [`languages/`](languages/) for language-specific guides.

---

## Burnout Protocol

| Level | State | Action |
|-------|-------|--------|
| 🟡 Yellow | Tired | Replace intensity with walks, passive only |
| 🟠 Orange | Recovery | Light movement, sleep focus, 3-7 days |
| 🔴 Red | Crisis | Complete rest, zero obligations, 1-2 weeks |

---

## License

Personal use. Not medical or professional training advice.
