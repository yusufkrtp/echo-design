# Audio direction

*Numbers and names as of version 1.3.*

Sound in Echo has two jobs: carry information the eye cannot take in during a
crowded fight, and keep the energy of the fight without turning into noise.
This document keeps the direction and the rules; it does not list files.

## Sound effects are generated, by default

Effects are computed from numbers (oscillator, envelope, filter) rather than
downloaded ([decision 0005](../decisions/0005-sound-effects-are-generated.md)),
for two reasons: **licence** (a generated sound has no owner) and **tuning** (a
sound is a set of numbers to adjust, not a file to search for). New generated
sounds are always appended at the end of the generator's list, because noise is
drawn from one seeded sequence and inserting a sound in the middle would change
every noisy sound after it.

Where synthesis could not make a sound recognisable, public-domain recordings
were layered in instead: Echidna's venom, the gunshots, Lightning's thunder,
the Laser's start and hum (a synthesised hum sat at 110 Hz, below what a phone
speaker can play), and the hits. Earlier fire sounds cut from impact
recordings read as knocks.

**General sounds were measured against reference games** (October 2026). The UI
click, level-up, Legendary, gem, pickup, hurt, shield break, death sounds and
hits sounded "simple" when synthesised and "cheap" as raw recordings. Hades
(plus Elden Ring, Sekiro and Clair Obscur: Expedition 33) was measured event by
event. The gaps:

- Tails were 5–20× shorter (a 0.1 s click against Hades' ~2 s boon pick; a
  Hades combat hit keeps a −12 dB body for ~150 ms).
- Nothing below 300 Hz or above 6 kHz, while the references carry 50–90% of
  their energy under 300 Hz and bell and air partials up to 16 kHz.
- Mono, one shared synthetic room, single-hit envelopes with no anticipation.
- Bells pitched to A major against a score centred on D.

The rebuilt sounds layer **anticipation → impact → body → tail**, keep the low
end (saturated harmonics carry it into 300–900 Hz so phone speakers still
deliver it), use plate, room and hall reverbs, tune bells to D / A / E, and play
as 44.1 kHz stereo (they are not positioned in the world, so the stereo
survives). Three candidates were built per sound and one was chosen.

**Every boss move has its own sound** (117 hooks), and each boss has its own
palette: Antaeus rock, the Nemean Lion big cats, Hydra swamp, Echidna serpent
and scream, Polyphemus giant and forge, Typhon volcano and storm. Mono except
the six biggest moments. Levels are matched on 400 ms loudness above 250 Hz.

## When sound becomes noise

| Mechanism | What it does | Why |
|---|---|---|
| Throttle | The same sound plays at most this often (per weapon: shot 25–60 ms, hit 30–70 ms; shotgun hit 70, Scythe 60, Lightning 50, Laser beam 150) | 11 pellets at once = crackle |
| Distance | Full volume to 300 px, silent at 1250 px | Echoes kill off-screen |
| Priority | With 16 voices busy, a shot cannot cut off a death | The important moment keeps its voice |

Each weapon has its own fire and hit sound, picked by bullet style. Echo shots
always use one shared echo-shot sound, and enemy attacks keep a generic hit.

Every sound has **random pitch drift** (10–18%), except musical ones (level-up)
and one-off ones (the player's death). Sound is tied to the **source**, not the
victim, or the Styx Ring would play once per tick per enemy. What a sound *is*
and how it *plays* (level, throttle, priority, drift) are kept apart: "too
shrill" is fixed in the first place, "too loud" in the second.

| Sound | What it says |
|---|---|
| Echo shot | An octave below your shot and quieter: your past firing, heard without looking |
| Minotaur charge | Its 0.6 s wind-up, hard to *see* in a crowd |
| Echo drain | An Eidolon is draining an echo |
| Blast | A Ker exploded; otherwise "my HP vanished for nothing" |
| Echo birth / echo break | The signature moment gliding up, and its reverse collapsing down |
| Hurt | The red flash's sound: a channel that needs no looking |
| Hatch | The companion hatched; once per run |
| Legendary | A Legendary card is on screen |

The bulletless weapons and every boss move have their own sounds; boss moves
do not borrow.

## Mute and levels

One tap mutes everything (whoever wants that wants it fast); a sound settings
panel has separate Effects and Music sliders. Mute alone is not enough: warning
sounds (the Minotaur charge, the echo drain) announce unseen danger, and
lowering the volume is the alternative to playing blind. Effects and music run
on separate buses; a slider **multiplies** the designed level (music sits at
−6 dB) instead of overwriting it; dragging does not write to disk; the panel
pauses the game and restores the previous pause state. The mute button sits
over the joystick zone, so it takes its tap first; otherwise every tap on it
would also start a joystick.

## Music

*This section describes the score as of mid-October 2026. Version 1.2 added a menu theme and a theme per map, and replaced the limbo and Typhon tracks; Typhon's phases no longer use layers. Those tracks are not described here.*

**Identity:** Hades energy (odd meters, ostinato, drums), Clair Obscur:
Expedition 33 lyricism (singable themes), Elden Ring weight (choir, organ, most
of all in Typhon). One shared signature, the **echo motif**: the last two notes
of a phrase come back quieter, from further away. In Typhon's fight, themes
return exactly 10 seconds later.

**Map tracks are combat music.** The player cuts down enemies the whole time,
so a calm track underneath sounded wrong. Every map 1 track keeps the drums and
an ostinato going from bar 3 to the end (124–160 bpm, odd meters,
Greek and Anatolian modes); sections change the colour, never drop to a rest.
The eight map 1 tracks differ by meter, mode and lead colour, for example 7/8 in
B Hicaz with solo clarinet, 6/8 C Phrygian brass riff, 4/4 E minor string
ostinato, 5/4 D Dorian staccato choir, 9/8 A Kurdi pizzicato with darbuka.

**Every map has its own colour**, so a map change is heard at once while the
energy stays the same.

- **Map 2** (Serpent Bed, the Hydra and Echidna): a darker register (celli
  and bass ostinatos, low brass; oboe, cor anglais, bass clarinet and celli
  leads instead of map 1's bright clarinet), woody and muffled drums (frame
  drum, log drums, claves, no snare backbeat), ponticello tremolo and a breathy
  choir, in Hicaz, Locrian, Kurdi and Hungarian minor. Meters run from 3/4 to
  11/8 and 12/8.
- **Map 3** (Etna, the last map) sounds like **war music**, because the run is
  nearing its climax: the Cyclopes' forge sits in the groove (anvil, brake drum,
  a struck metal plate), snare marches, heavy brass in unison, full choir pads
  and shouts, Phrygian and harmonic minor. Here the echo motif is a distant
  solo horn.
- **Limbo has the one calm track**: the only place with no enemies steps out of
  the fight musically too. A bittersweet theme on solo cello, then solo violin,
  then violin with a wordless choir, over piano arpeggios and strings that
  swell and recede, coloured for limbo: a lyre ostinato over a low D drone, a
  breathy distant choir, and the Sphinx's riddle as an alto-flute phrase with a
  Phrygian E♭ that never resolves. 3/4, ♩ = 72, no drums, about 3 LU under the
  combat tracks.

| When | Track |
|---|---|
| Menu | silence until version 1.2; a looping menu theme since |
| Map 1 / 2 / 3 | a **playlist** per map, shuffled: eight tracks each (~20 min per map), 94–233 s per track |
| A boss spawns | the boss's own track (157–183 s): a 3.2–4.2 s **entrance sting** matching the entrance (earth crack, roar and pounce, swamp, nest, footsteps, eruption), then a loop that starts after the sting |
| Phase threshold | the boss's **rage layer**, clearly bigger (more drums, brass, choir). Typhon has three: Storm, Etna, Burial |
| Limbo opens | the calm track (180 s loop, 2.5 s fade in); the map transition's veil stops it and the next map's playlist starts |
| You died | the game-over track, **not looped**: the silence after it is part of the screen |

**Two players, crossfaded.** With one player a track change is a **silence**,
and a boss spawn, the loudest moment, would be the weakest audio moment.

| Decision | Why |
|---|---|
| Fade 1.2 s, **0.35 s for bosses** | A boss is a surprise; a long fade announces it |
| Requesting the track already playing does nothing | Otherwise every map entry would restart it: "the music glitched" |
| Playlists **shuffled as a bag**: every track once before any repeats, never the same track twice in a row; the next track starts one fade before the end | Minutes on one map, a new run every few minutes; an in-order list gave every run the same sequence. Checked automatically |
| A map change reshuffles that map's bag; back on the same map after a mid-boss, the bag continues | Each map starts fresh; after a boss the next track is new, never the interrupted one restarted |
| A phase is a **layer** entering at **the same second**, not a pitch shift | +6% pitch on an orchestra sounds out of tune, and a restart sounds like a reset. Tracks without a layer fall back to pitch |
| Equal-power fade (sin/cos) in linear gain | A linear fade in dB dug a ~35 dB hole |
| Loudness targets: boss −12 LUFS, map −13, death −15, ceiling −1 dBFS (−2 for the map tracks, since the compressed format overshoots by ~1 dB) | The in-game loudness stays consistent across tracks |

**Boss tracks.** Each boss has its own motif and colour:

- **Antaeus**: earth drums and choir grunts (7/8).
- **Nemean Lion**: the hunt, a prowling stalk (muted horn, pizzicato) that
  snaps into pounces with a string run, a brass rip and a tutti hit (12/8);
  phase 2 is a brawl with a Heracles trumpet counter-theme.
- **Hydra**: a three-head canon in the swamp (6/8); phase 2 brings golden
  trumpets for the Immortal Head.
- **Echidna**: a twisted lullaby with organ (3/4); in phase 2 the shadows of her
  children quote the Lion and the Hydra.
- **Polyphemus**: a forge march in map 3's Etna colour; his "eye" note exists
  only in phase 1, and the rage layer is blind.
- **Typhon**: built in 6-bar units of exactly 10 seconds, quoting every earlier
  boss.

**Sting and loop.** A boss track and its layers share one synchronised stream
and one loop point. The engine's seek to that point was measured to be
sample-exact and identical in every layer, so layers stay aligned after each
loop. The sting is mixed on its own and fades out 25 ms before the loop point,
so nothing of it rings across the seam.
