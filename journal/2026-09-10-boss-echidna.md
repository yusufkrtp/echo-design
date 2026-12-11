# Map 2 gate boss: Echidna

*Journal entry, 10 September 2026. Numbers and names as of that date, not version 1.3.*

> *"Is your past only yours?"*

### The core idea

The game's signature mechanic: **your last ten seconds come back and fight for
you.** Echidna, mother of monsters, does the opposite and uses your past as a
womb: **she gives birth not on herself but ON YOUR ECHOES.**

The economy flips. Stockpiling echoes was good; here every echo is a birthplace.
And **Detonate Echo**, until now a way of "spending the fade", becomes an
*intervention*: detonate your echoes while a birth mark shows, and the birth has
nowhere to happen.

The answer is **taught beforehand** by the roster: Drakaina lays eggs on echoes,
and detonating breaks those too. Eidolon asks *"will you protect your past"*;
Echidna asks *"is your past only yours"*.

### Why the birth mark is not a separate object

Drakaina's egg is a **clock**: shootable, with its own health, independent of
its mother. Echidna's mark is a **target marker**: it cannot be shot, and only
the echo disappearing or the mother dying cancels it. As a separate object it
would raise "can I shoot this too?" and blur the single answer.

The mark **follows the echo** (echoes move while playing back). Fixed in place,
it would read as "dodge that spot", not "break my echo".

### Serpent armor: the siblings or the mother?

A boss that stands still needs pressure from the births, or the player backs off
and shoots in comfort. **Every living child cuts damage to the mother by 12%**,
capped at 4 (48%). The decision: *clear the siblings, or push the mother?*

Slow, not invulnerable: Antaeus's ground-regeneration rule. The reduction is
**additive** (`1 − n × 0.12`): the screen shows "how many scales are left", so
scale count and feel should relate linearly. **No tether lines** (the Eidolon
lesson): a row of scales above the body, one disappearing per dead child.

### Which child she spawns

**One of the types you killed most this run**, from her children only
(Cerberus, Chimera, Gorgon, Ker): the fight becomes a readable *summary* of the
run. The pool is **intersected with the map's roster**, which leaves Chimera out
on map 2: Cerberus, Chimera, Gorgon, Ker → Cerberus, Gorgon, Ker.

> Rejected: *"spawn the type that hurt you most."* Crueler but unreadable: the
> player keeps no damage ledger, while kill count is something they feel.

**Without echoes, births happen on the mother.** Not building echoes must not
*make the fight easier*; measured: the no-echo run also takes 63.5 s, 7 births.

### Measured numbers

An Echidna fight simulation. Echidna spawns **~530 s** into the run (map 1 gate
at 270 s + Lion ~50 s + map 2's clock 210 s): player level 32, difficulty 6.30,
**effective health 20,790** (raw 3300).

| Scenario | Time | Born | Armor active | Avg. damage mult. |
|---|---|---|---|---|
| Naive (ignores the siblings) | 81.6 s | 4 | 90% | 0.64 |
| Skilled (clears the siblings first) | **63.5 s** | 7 | 17% | 0.98 |
| Intervening (detonates when the mark shows) | **60.3 s** | 6 | 13% | 0.98 |
| No-echo player | 63.5 s | 7 | 17% | 0.98 |

- **Decision or delay?** Clearing the siblings shortens the fight **22%**.
  Without a difference it would repeat the Sphinx's 90% armor: length, not
  difficulty.
- **Does detonating work?** Births 7 → 6, time 63.5 → 60.3 s. It is an *answer*.
- **Did skipping echoes make it easier?** No.

**Health set by measurement:** at 1250 the fight lasted **22 s**, a third of the
target, because of the player's DPS at that point. 3300 at ~358 DPS lands in the
60-75 s band.

> The simulation's first run reported zero births while the armor was active
> for 13.9 s. The birth counter was incremented inside a callback that captured
> it by value, so the outer counter never moved; it now counts the living
> children directly. A measuring tool's most dangerous failure is a calm,
> inconsistent table.

### Reward: Serpent's Embrace

Echoes **pull the crowd**: ordinary enemies within 600 px head for the nearest
echo instead of the player. Echidna turned echoes into a birthplace; the reward
turns that around: your echoes still attract others, but **you** bring them, and
where they arrive is a trap. The echo was a position, an obstacle
([Lion's Hide](2026-09-10-lions-hide.md)), and now **bait**, all on the same
sentence.

**Weaker than the boss's version:**

- **Bosses are exempt** (as with Gaia's Wound and Lion's Hide).
- **600 px radius**, a bit wider than bullet range. Pulling from the far side of
  the map would mean never being chased.
- **The echo becomes Eidolon bait**: every pulled enemy stands next to it.

### Verification

The smoke check holds the chain: the mark opens on **the echo**, a full mark
requests a real type, **the birth is cancelled if the echo goes**, and a living
child cuts damage. A map-transition simulation derives rewards from **the boss
name**: Gaia's Wound → Lion's Hide → Serpent's Embrace.

Screenshots caught two things the numbers could not. The scales at y = −88 were
*inside* the body, and custom drawing renders behind the sprite, so they moved
above it (y = −205) with a dark backing. The birth mark's pulse sat on the echo's
own 26 px lifetime ring, so it moved outside the mark's **outer** edge (a new
ring goes *outside* existing ones, not between them).

**Not seen on a phone yet.** To check: is the 1.3 s mark window enough to
detonate, do four scales read in a crowd, is the birth mark mistaken for an
orange hazard, and is the phase 2 relocation noticeable.
