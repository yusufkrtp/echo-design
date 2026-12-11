# Nemean Lion's reward: Lion's Hide

*Journal entry, 10 September 2026. Numbers and names as of that date, not version 1.3.*

The boss reward doctrine: a reward works on the **echo system** and is **the
answer to the question of the boss you beat**. The Lion's question is positional
(*"do you choose where you pounce?"*), and the way to win the fight is to choose
where a charging body will stop. The reward turns the same sentence around:
**an ordinary enemy that runs into your echo is staggered.** Now where you leave
your echo cuts off the enemy's path.

So the echo gained a third job. First it was a **position** (barrel heat,
Mneme); with Gaia's Wound it became a **claim on the ground**; now it is an
**obstacle**. All three ride on the same single decision (where do I leave my
echo); no new system is added next to it.

| Number | Value | Why |
|---|---|---|
| Stagger | **0.8 s** | The Lion's own stagger is 2.8 / 3.6 s. A reward must **always** be weaker than the boss's version, the same logic as the echo trail's enemy slow (0.85) vs the boss's crater (0.55) |
| Cooldown | **3.0 s** | Per enemy. Without it an enemy standing on the echo would re-stagger every frame, turning the echo into a **permanent** wall and making crowds meaningless |
| Radius | **46 px** | The size of the echo's body. The Lion's echo-hit radius (72) was deliberately not reused: it measures *something else* (the pounce eating the echo) and has *a different* result (breaking the chain, **not** opening the hide) |

**Bosses are exempt**, for the same reason as with cracked ground: a boss's own
rhythm should not be broken by a passive reward of the player's. The Lion's own
collision with echoes is unchanged.

The smoke check tests six things separately: no stagger without the reward,
stagger plus speed reset with it, recovery at the end, the cooldown, the boss
exemption, and cleanup when the rewards reset.
