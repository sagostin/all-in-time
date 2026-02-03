# Memory Techniques for Systems Thinkers

## Your Cognitive Advantage

As a systems engineer, your brain excels at:
- **Pattern recognition** — Seeing structures and rules
- **Abstraction** — Understanding systems at multiple levels
- **Chunking** — Grouping related concepts into units
- **Mental modeling** — Building internal representations

This guide leverages these strengths for accelerated language acquisition.

---

## The Meta-Framework: How Memory Works

```
ENCODING → STORAGE → RETRIEVAL
   ↓          ↓          ↓
 Input     Consolidate   Recall
(learning)  (sleep/time)  (use it)
```

**Key insight**: Memory is not about storing more — it's about creating **retrieval paths**.

More connections = more paths = better recall.

---

## Technique 1: Spaced Repetition (The Algorithm)

### The Science
Memory decays exponentially. Review at optimal intervals to maximize retention per time invested.

### Pimsleur's Graduated Intervals
```
5 sec → 25 sec → 2 min → 10 min → 1 hr → 5 hr → 1 day → 5 days → 25 days → 4 months → 2 years
```

### Anki's Algorithm (SM-2/FSRS)
Dynamic intervals based on your performance:
- **Easy**: Interval × 2.5
- **Good**: Interval × 2.5 (default)
- **Hard**: Interval × 1.2
- **Again**: Reset to minutes

### Implementation
1. Use **Anki** (implements this automatically)
2. Never skip reviews (the algorithm depends on it)
3. Be honest with ratings (lying breaks the system)
4. Sleep consolidates memory — review before bed

### Engineer's Insight
Think of SRS as **garbage collection with TTL**. Each successful recall extends the TTL; each failure reduces it. The system optimizes for minimum reviews while maintaining the data.

---

## Technique 2: Chunking (Pattern Abstraction)

### The Science
Working memory holds ~7±2 items. Chunking groups items into single "chunks."

### Language Application

**Instead of**:
```
我 (I) + 是 (am) + 中国 (China) + 人 (person)
= 4 items
```

**Learn as**:
```
我是中国人 (I am Chinese) = 1 chunk
```

### Levels of Chunking

| Level | Example (Mandarin) | Unit |
|-------|-------------------|------|
| Character | 中 | Radical + components |
| Word | 中国 | Multiple characters |
| Phrase | 去中国 | Verb + object |
| Sentence | 我想去中国 | Complete thought |
| Pattern | 我想 + [verb] | Template |

### Systems Integration Pattern
Learn **templates** rather than individual sentences:

```
Template: 我想 + [VERB]
我想吃 (I want to eat)
我想喝 (I want to drink)
我想去 (I want to go)
我想看 (I want to see)
```

One pattern = infinite sentences.

### Engineer's Insight
Chunking is **abstraction**. Just as you create classes/interfaces to represent patterns in code, create linguistic "interfaces" that you can instantiate with vocabulary.

---

## Technique 3: Memory Palace (Method of Loci)

### The Science
Spatial memory is ancient and robust. By placing information in imagined locations, you leverage this system for arbitrary data.

### How It Works

1. **Choose a familiar place** (your home, office, commute route)
2. **Define stations** (front door, couch, TV, kitchen...)
3. **Place vivid images** at each station
4. **Walk through mentally** to retrieve

### Language Application

**For Mandarin Tones** (example palace: your living room):

| Station | Tone | Image |
|---------|------|-------|
| Door | 1st (high flat) | Doorbell stuck ringing HIGH note |
| Couch | 2nd (rising) | Someone asking "what?" — rising confusion |
| TV | 3rd (dip) | U-shaped satellite dish (dip shape) |
| Kitchen | 4th (falling) | Angry chef SLAMMING knife down |

**For Vocabulary Batches**:
- Use different rooms for different categories
- Kitchen = food vocabulary
- Bedroom = daily routine verbs
- Office = work/professional terms

### When to Use
- Initial vocabulary dumps (first 500 words per language)
- Specific lists (numbers, days, months)
- Confusing similar items (tone pairs, case endings)

### When NOT to Use
- Real-time conversation (too slow)
- After initial learning (SRS is better long-term)

### Engineer's Insight
Memory palace is a **hash table** with spatial keys. The location acts as a deterministic address for retrieval. Initial setup is O(n), but retrieval becomes O(1) after encoding.

---

## Technique 4: Heisig Method (Component Decomposition)

### The Science
Complex items are easier to remember when broken into meaningful components with stories.

### Application: Chinese Characters

**Example: 好 (hǎo = good)**

Components:
- 女 (woman)
- 子 (child)

Story: "A woman with a child is GOOD"

**Example: 安 (ān = peace)**

Components:
- 宀 (roof)
- 女 (woman)

Story: "A woman under a roof is at PEACE"

### Systematic Approach

1. **Learn radicals first** (214 traditional, ~100 essential)
2. **Assign keywords** to each radical
3. **Create stories** connecting components
4. **Build compound characters** from known parts

### Resources
- **Remembering the Hanzi** (Heisig) — Mandarin version
- **Remembering the Kanji** — Same system for Japanese
- **HanziHero**, **Skritter** — Apps using this method

### Engineer's Insight
This is **object composition**. Characters are composed of primitive objects (radicals). Once you know the primitives, you can decode new characters through composition.

```python
class 好(女, 子):  # Good = Woman + Child
    meaning = "good"
```

---

## Technique 5: Pattern Recognition (Grammar as System)

### The Science
Languages are rule-based systems. Identifying patterns accelerates acquisition.

### Mandarin Patterns

**Topic-Comment Structure**:
```
[TOPIC] + [COMMENT]
苹果，我喜欢 (Apples, I like them)
         ↓
Topic    Comment
```

**Verb Complement Pattern**:
```
[VERB] + 得 + [DESCRIPTION]
他跑得很快 (He runs very fast)
  ↓    ↓    ↓
verb  得  complement
```

### Russian Patterns

**Case Pattern Recognition**:
```
Preposition → Case
в/на + Accusative = motion to
в/на + Prepositional = location at
с + Instrumental = with
с + Genitive = from
```

**Aspect Pattern**:
```
делать → сделать (imperfective → perfective)
писать → написать
читать → прочитать
Pattern: на- prefix often = completion
```

### Portuguese Patterns

**Verb Conjugation Families**:
```
-AR verbs: fal-o, fal-as, fal-a, fal-amos, fal-am
-ER verbs: com-o, com-es, com-e, com-emos, com-em
-IR verbs: part-o, part-es, part-e, part-imos, part-em
```

### Engineer's Insight
Grammar is **regex for language**. Identify the patterns, and you can generate (and parse) infinite correct sentences.

---

## Technique 6: Elaborative Encoding (Hook Systems)

### The Science
Memory improves when new information connects to existing knowledge.

### Number-Shape System (for digits)
| Number | Shape | Image |
|--------|-------|-------|
| 0 | Ball | ⚽ |
| 1 | Candle | 🕯️ |
| 2 | Swan | 🦢 |
| 3 | Handcuffs | ⛓️ |
| 4 | Sailboat | ⛵ |
| 5 | Hook | 🪝 |
| 6 | Elephant trunk | 🐘 |
| 7 | Cliff | 🗻 |
| 8 | Snowman | ⛄ |
| 9 | Balloon | 🎈 |

**Use**: Remembering tones, numbered lists, phone numbers

### Sound-Alike Hooks
Connect foreign words to English sounds:

**Russian**: Книга (kn-EE-ga) = book
Hook: "I NEED-a book" (kn-EE-ga → need-a)

**Mandarin**: 谢谢 (xiè xie) = thank you
Hook: "Shay shay" → "Shay" like you're waving goodbye with gratitude

### Engineer's Insight
This is **pointer aliasing**. You're creating references from new memory locations to existing, stable memory addresses.

---

## Integration: The Systems Approach

### Stack for Each Language

```
┌─────────────────────────────────────┐
│ LEVEL 4: Output (Speaking/Writing) │
├─────────────────────────────────────┤
│ LEVEL 3: Comprehension (Listening) │
├─────────────────────────────────────┤
│ LEVEL 2: Pattern Recognition       │
│          (Grammar as System)       │
├─────────────────────────────────────┤
│ LEVEL 1: Vocabulary Foundation     │
│          (SRS + Chunking + Palace) │
└─────────────────────────────────────┘
```

### Daily Workflow

| Time | Activity | Technique |
|------|----------|-----------|
| Morning | Anki reviews | SRS |
| Commute | Podcast | Pattern recognition |
| Lunch | 5 new character mnemonics | Heisig decomposition |
| Evening | Chunked phrase practice | Chunking |
| Pre-sleep | Memory palace review | Method of Loci |

### Technique Selection Matrix

| Goal | Best Technique |
|------|----------------|
| First 500 words | Memory Palace + SRS |
| Chinese characters | Heisig decomposition |
| Grammar rules | Pattern recognition |
| Long-term retention | Spaced repetition |
| Similar items | Elaborative hooks |
| Phrases for speaking | Chunking |

---

## Anki Settings for Engineers

### Recommended Settings

```
New cards/day: 15-20
Reviews/day: No limit (trust the algorithm)
Learning steps: 15m | 1d
Graduating interval: 2 days
Easy interval: 4 days
Starting ease: 250%
```

### Card Design Principles

1. **Minimum information** — One fact per card
2. **Context** — Include example sentence
3. **Audio** — Add pronunciation
4. **Cloze deletions** — Better for sentences

### Example Card (Mandarin)

**Front**:
```
我想 ___ 中国菜。
(I want to ___ Chinese food.)
```

**Back**:
```
吃 (chī) - to eat

我想吃中国菜。
Wǒ xiǎng chī zhōngguó cài.
[Audio]
```

---

## Weekly Review Protocol

### Sunday (15 min)
1. Review memory palace stations (still vivid?)
2. Check Anki stats (retention rate?)
3. Identify weak patterns
4. Adjust technique allocation for next week

### Retention Targets
- **Mature cards**: 90%+ retention
- **Young cards**: 80%+ retention
- **Below target**: Add more hooks/stories/images

---

## Key Takeaways

1. **SRS is the backbone** — Handles retention automatically
2. **Chunking accelerates** — Learn patterns, not words
3. **Decomposition for characters** — Heisig method
4. **Memory palace for dumps** — Initial vocabulary loading
5. **Pattern recognition for grammar** — Think like a parser
6. **Hooks for stickiness** — Connect new to known
7. **Sleep consolidates** — Review before bed
8. **Trust the system** — These techniques work over time
