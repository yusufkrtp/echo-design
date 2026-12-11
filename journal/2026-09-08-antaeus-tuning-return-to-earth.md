# Antaeus tuning: measuring tool, Return to Earth, HP and range

*Journal entry, 8 September 2026. Numbers and names as of that date, not version 1.3.*

> *The HP numbers below were later superseded: Antaeus's HP is now **4800**
> (18 Sept: a phone run showed the simulations were 2-4× off), and his speed went
> 70 → 90 (24 Sept).*

## A measuring tool for fight length

Playtest note: *"I cut him off 3 times, it took 20 seconds."* Four candidate
levers: HP 1500, ground regeneration 40/s, slam range 620, slam interval 2.6 s.
**Change a number without picking the lever, and the boss gets "long", not
"hard".**

A new boss-fight simulation replaced the boss row of the power simulation,
which measured **swarm DPS**: against a single boss, Piercing Tip, Second Pistol
(fires backwards) and Ixion discs (100 px radius) are wasted, shotgun pellets
miss, and heat stays low. Craters **pile up** (25 s each, a new one every 2.6 s,
about nine at once), so the tool steps every crater's life cycle frame by frame
and asks the boss's feet the same question the game does: intact or cracked?

Result (from 420 px, at 180 s, weapon build):

| Lever | −25% | +25% | Sensitivity |
|---|---|---|---|
| Distance | 16.5 s | 27.4 s | **50%** |
| HP | 17.2 s | 26.8 s | **44%** |
| Ground regeneration | 21.3 s | 22.6 s | 6% |
| Slam interval | 22.0 s | 22.3 s | 2% |
| Heat (standing) | 22.0 s | 22.0 s | 0% |

**Distance sets the fight length, not ground regeneration** (240 px: 12.7 s,
560 px: 29.3 s, same build). Regeneration barely works: the boss stands on
intact ground only **24%** of the time, because his own slam line starts at his
feet (the [line-crater decision](2026-09-05-slam-is-a-line.md)). Removing regeneration
cuts the fight by 12%; doubling it changes nothing. The boss's only mechanic is
shut off by **his own attack**.

The only invented number is the hit multiplier (0.055, solved back from the
~20 s seen on the phone). A sweep from 0.02 to 1.0 gives the same dominant lever
on every row.

## Second attack: Return to Earth

*"Bosses must not have a single attack, or they don't feel like bosses."* The
measurement said where to add it: a player who backs off can silence the only
attack. The new attack **has no range.**

**A leap, not a charge.** Antaeus's identity is contact with the ground; a
running Antaeus is detached from it and does Minotaur's job. A leap plays the
myth in reverse: Heracles lifted him off the ground; here he leaves it by choice,
so ground regeneration stops while he is airborne.

**The trigger is an HP threshold** (at 60% and 30% health), not time or
distance; otherwise a close-range player might never see the boss's second face.
Measured: exactly 2 leaps at every distance (240 / 420 / 560 px), fight
73.7 → 78.9 s (+7%, 5.2 s airborne).

**The marker follows, then locks.** It tracks you until the last moments before
landing, then freezes, turning from orange to red with a cross. Full tracking
would be unavoidable; none would need only one step. In between, the player
chooses when to run.

**Lock time 0.5 → 0.9 s, leap time 2.2 → 2.6 s (9 Sept).** Playtest note: *"the
drop-from-the-sky attack is way too hard to dodge."* It was **impossible**: in
0.5 s the player (320 px/s) covers 160 px, and the landing crater has a 180 px
radius. At 0.9 s it is 288 px, a 108 px margin that needs an immediate reaction.
Leap time grew so the follow window stays 1.7 s. The body's descent matches:
instead of a symmetric `sin(t·π)` arc it rises fast (0.45 s), hangs, and **falls
slowly during the lock**, so "falling" means "the spot is fixed, run".

**Invulnerable while airborne.** Otherwise auto-aim would keep firing at a boss
that is "off screen", a visual lie. The 2.6 s in the air is a window the player
loses, on purpose.

**The landing crater costs the boss:** radius 180 px (twice the slam), lifetime
40 s (vs 25), so his time on intact ground drops from 25% to 21%. That ties the
second attack to the mechanic instead of being "a second thing to dodge". The
smoke check covers the threshold, airborne invulnerability, the lock, and no
double trigger (regeneration can lift HP back over a threshold, so the counter
is index-based).

## HP is the lever; range grows

Re-measured after the leap. Earlier fixes (crater visibility, the end of the
[knockback lock](2026-09-06-knockback-slows-walking.md)) had outgrown HP 1500.
Sensitivity: HP **37%**, ground regeneration 9%, slam interval 4%, slam range
**0%**. HP went to 2600: **46.6 s** (was 30.1 s), inside the ~45-55 s target;
re-measured, HP sensitivity rose to 42%.

**Range was 0% because it was never a limit**: 620 px exceeded the player's
589 px bullet range, and the leap has no range. Shrinking it looks natural but is
wrong: the boss (70 px/s) can never catch the player (320 px/s) on foot, so the
slam is his **only reach**, and a shorter range would open a safe pocket. The
range was **raised to 900 px**: backing off is no longer free.
