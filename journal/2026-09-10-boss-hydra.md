# Map 2 mid-boss: Hydra

*Journal entry, 10 September 2026. Numbers and names as of that date, not version 1.3.*

> *"Are you killing it, or postponing it?"*

### The core idea

In the myth every head cut from the Lernaean Hydra grows back; Heracles wins only
when Iolaus **cauterizes** the stumps with fire. The solution is not "hit harder"
but **a second thing that makes the hit permanent**.

Here that second thing is the core of the game: the **echo**. A head killed
normally comes back; a head that dies **near an echo** is gone for good.
Iolaus's torch = the player's past.

### Why map 2's mid-boss

Map 2's whole question is the echo. Before Echidna says *"your echoes are someone
else's birthplace"*, the player has to form **"my echoes are MY weapon"** once.
The same ramp as Antaeus → Lion on map 1: Hydra teaches the echo as a **weapon**,
[Echidna](2026-09-10-boss-echidna.md) turns it into a **weakness**.

> Mid-boss, not gate boss: the answer fits one sentence ("kill it next to your
> echo"), and once learned the fight is linear. A gate boss must keep demanding
> decisions; Echidna asks "which echo am I spending" at every birth.

### Why heads are not separate objects

As with Echidna's birth mark: separate objects raise "which one am I aiming at"
and blur the single answer. Heads are **counters that absorb** the damage dealt
to the body: you always hit the Hydra, and the damage goes to a head first.

Damage goes to **one** head, not split: split damage would make heads die
together, and "I cut a head" would never be a readable event.

The body takes **no damage** until every head is sealed for good: a full gate,
not partial armor. Echidna's question is "siblings or mother", with both answers
valid; Hydra's is *"how are you killing it"*. With partial armor the player would
push the body and never learn the mechanic.

### Fatigue: a rule born from measurement

Without fatigue, a Hydra fight simulation ran a naive player (fighting away from
echoes) for 420 s: **70 heads returned, zero sealed, the fight never ended.** A
mid-boss should teach the mechanic, not wall the player.

Antaeus's ground-regeneration doctrine: **ignoring the mechanic should be slow,
not impossible.** Each returning head loses 35% of its health; below 20% of its
starting health it seals when cut, echo or not. 900 → 585 → 380 → 247 → 161: it
**runs out after four returns**. True to the myth: Heracles did cut heads without
fire, he just could not finish them. Here he can, slowly; that time is the price
of not learning the mechanic.

### Reward: Iolaus's Torch

An enemy dying near an echo **extends that echo's life**. Killing next to the
echo no longer only "makes it stick"; it **keeps the echo alive**. It is also
Lamia inverted: Lamia stood by the echo and *grew*; now what dies by the echo
*feeds* it. The echo was a position, an obstacle (Lion's Hide), bait (Serpent's
Embrace); now it **can be fed**.

The echo's age is rewound; its lifetime is not raised. The echo's power and look
are a function of **age**; a longer lifetime would only slow the fade and leave
a "fresh-looking but weak" echo.

**Weaker than the boss's version:**

- **A single death adds little** (1.5 s of a 40 s life, 4%): you have to mow down
  a crowd at the echo's feet to feel it.
- **Capped** at half its lifetime. Otherwise pulling the crowd onto the echo
  (exactly what Serpent's Embrace does) would make it **immortal**, and the idea
  of "your past lives once more" would be gone.
- **Bosses don't count**, as with all four rewards.

### Verification

The smoke check holds five links: no body damage while heads remain, a head
dying without an echo returns, one dying near an echo seals, a fatigued head
seals without an echo, and the body opens once all heads are sealed; plus the
reward's cap.

**The head counter was redrawn three times** so that alive / returning / sealed
separate at a glance. Fill vs outline, size plus brightness, and colour all
failed: the countdown arc is teal and covers most of the ring, so any colour
turned into a teal circle while it filled. **The colour channel was unusable
here.** The fix is **shape**: a waiting head is a **socket** open at the top (a
half arc from below) with a grey counter rising inside; teal is only for living
heads. A living head's **size shows its fatigue**, so "why did this head drop so
fast" has an on-screen answer.

Not seen on a phone yet.
