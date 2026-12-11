# Boss rewards: Gaia's Wound

*Journal entry, 7 September 2026. Numbers and names as of that date, not version 1.3.*

Boss rewards are kept in a ledger separate from the upgrade pool. Upgrades are
offered and **chosen**, while a boss reward (at the time) came without a choice;
sharing the pool would have needed a "never offer this" exception.

> *Superseded: boss rewards now offer three paths (echo path / Narcissus path /
> trade-off); see
> [decision 0011](../decisions/0011-fusion-cards-in-the-shop.md).*

**Antaeus → Gaia's Wound.** **Your echoes rise once**: an echo whose life runs
out comes back in place with half its life restored. And the spot where it is
born (and rises) turns into cracked ground (radius 95, 14 s).

**Why the rise (10 Sept).** At first the reward only cracked the ground.
Playtest note: *"doesn't really feel like a reward."* Cracked ground only stops
ground regeneration, which only Antaeus has, so it worked only against **the
boss you had just beaten**. Worse, cracked ground is Antaeus's **weakness**
(Heracles lifts him off the earth): the reward handed the player his weakness,
not his strength (renewal on contact).

- **Once only.** Echoes *must* fade or they pile up and play for you; rising
  once nearly doubles uptime without breaking that rule.
- **Age is rewound; no new echo is born.** A new echo would take your *current*
  recording, a hidden refresh card. Strength follows age, so it returns too;
  barrel heat resets, so recording quality still matters in the second life.
- **The rise spot cracks**, a **gold ring** opens, and a risen echo keeps a gold
  mark, so a second-life echo can be told from a fresh one.
- **Ground cracks at birth, not continuously.** A trail every frame would fill
  the hazard cap (28) in seconds and crowd out Antaeus's craters. **No damage**:
  a statement about the ground, not a trap that would copy Empusa's embers or
  clash with the Styx Ring. It goes through the same hazard path as everything
  else (cap, priority, cleanup), in the echo's turquoise.
- A 5 s HUD line answers "what just happened"; the ledger resets at run end so
  it does not leak into the next run.

Cracked ground stays narrow on purpose (only Antaeus regenerates on ground);
the infrastructure lets ground state become an input for later bosses. The
general cracked-ground slowdown applies to the reward too, but **weaker than the
boss's** (enemy 0.85 / player 1.00; see
[The reward is not as strong as the boss itself](2026-09-10-reward-not-as-strong-as-the-boss.md)).

**Verification.** The smoke check covers the grant, no double grant, the
cracked-ground marking, and the rise (none without the reward, age rewinds,
**never twice**). A screenshot caught what the numeric tests missed: the gold
ring first had the same radius as the life ring and looked like one two-coloured
ring. Regeneration measured **0** on cracked ground and **+19.2** on intact
ground (30 frames). A map-transition simulation runs the whole chain: Antaeus
dies → reward → echo born → cracked ground appears (`0 → 1`).

*Later: Echidna's reward (Serpent's Embrace) and Typhon's (Etna's Embers) were
designed; see [Echidna](2026-09-10-boss-echidna.md) and
[Etna](2026-09-11-map-3-etna.md).*
