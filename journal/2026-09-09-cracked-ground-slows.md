# Cracked ground now slows whatever walks on it

*Journal entry, 9 September 2026. Numbers and names as of that date, not version 1.3.*

Playtest note: *"Antaeus's cracked ground should slow down the creatures that
walk on it (except Antaeus); that's what makes sense."*

A fair objection, and it extends the mechanic for free. Until now the crater
said **one thing**: the boss cannot heal here. Once the boss died (or for the
rest of the run with the Gaia's Wound reward) the same crater meant nothing. Now
every ordinary enemy walking on it limps at **0.55** speed, so the crater becomes
*area denial* and keeps its meaning after the boss.

**Bosses are exempt from the normal walking slow.** Antaeus does not stumble on
his own wound. The Nemean Lion does not take the generic slow either; his
relationship with cracked ground is different: only when he enters it during a
pounce does he go into a special stagger state.

**The player slows down too, but less** (**0.80**). The first version exempted
the player; that was a misreading: the requested exemption was for *Antaeus*,
not the player. Cracked ground is a **property of the area**: whatever stands on
it should limp, otherwise "the ground is broken" becomes decoration for the
player. The two multipliers differ on purpose: if they were equal, the relative
speed inside the crater would not change and the area denial would cancel
itself out.

The check runs every **0.15 s**, not every frame: the set of craters is small,
but the scan multiplies with enemy count, and late-game stutter is already an
open issue. In 0.15 s an enemy moves at most ~16 px, which is not visible. The
smoke check covers all three rules.
