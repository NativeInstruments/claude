# Production across all genres

What holds for the demo projects of all analyzed expansions together: group layouts, the kit pad layout, pattern and section lengths, the master chain, and per topic the figures over all genres. The genre files in `genres/` give the same per genre. At the end: the tuning of the sounds as they load, writing a bed under speech, and module parameters that behave unexpectedly.

## Group layouts

Group roles in project order (by group name), the most common layouts:

- drums / drums / drums / drums (8)
- drums / drums / drums / drums / drums / drums (7)
- drums / bass / synth / fx (6)
- drums / drums / drums (5)
- drums / drums / drums / drums / drums (5)
- drums (4)
- drums / drums / drums / drums / drums / drums / drums (4)
- drums / bass / synth / vocal / fx (3)
- drums / synth / bass / fx (3)
- drums / synth / bass (3)
- drums / synth / fx / send fx (3)
- drums / bass / synth / synth (3)

## Drum kit pad layout

Sound index (0 = pad 1, bottom left) of the drum groups and the role their sound names say, as a share of the kits analyzed:

| Pad | Most common roles |
|---|---|
| 1 | kick 53 %, perc 8 %, melodic 7 % |
| 2 | snare 41 %, clap 10 %, perc 8 % |
| 3 | closed hat 42 %, perc 9 %, melodic 8 % |
| 4 | open hat 33 %, closed hat 11 %, perc 10 % |
| 5 | kick 37 %, melodic 10 %, perc 9 % |
| 6 | snare 29 %, clap 18 %, perc 10 % |
| 7 | perc 18 %, shaker 15 %, closed hat 14 % |
| 8 | perc 18 %, closed hat 17 %, melodic 13 % |
| 9 | melodic 22 %, perc 21 %, sfx 9 % |
| 10 | melodic 23 %, perc 20 %, sfx 12 % |
| 11 | melodic 28 %, perc 18 %, sfx 13 % |
| 12 | melodic 29 %, perc 18 %, sfx 15 % |
| 13 | cymbal 31 %, melodic 22 %, sfx 15 % |
| 14 | melodic 33 %, sfx 16 %, (other) 11 % |
| 15 | melodic 45 %, sfx 13 %, (other) 10 % |
| 16 | melodic 48 %, sfx 16 %, (other) 10 % |

## Patterns and arrangement

- Pattern lengths (bars): 4 (11756), 8 (6037), 2 (3224), 1 (2001), 16 (751), 6 (84), 3 (78), 9 (67).
- Scene names: Intro (527), Outro (354), Hook (331), Verse (236), Main (169), V (146), Bridge (137), Chorus (120), Break (118), Drop (91), End (62), Verse Pt (41), Verse B (37), Verse A (34), Hook Pt (33).
- Sections per project: median 7, range 0–38.
- Section lengths (bars): 4 (3392), 8 (2256), 2 (545), 16 (264), 1 (235), 6 (46), 3 (26), 7 (15).

## Instruments and effects

- First module of each sound (its source): Sampler (25166), Massive (1305), Audio (952), Reaktor 6 (320), Percussion (162), Hi-hat (141), Reverb (131), Snare (89), Kick (85), Bass Synth (83), Beat Delay (82), Poly Synth (67).
- Effects on sounds: EQ (3403), Beat Delay (2187), Compressor (2178), Reverb (1688), Metaverb (1573), Filter (1464), Transient Master (768), Saturator (674), Chorus (649), Grain Delay (638), Reverb (Legacy) (501), Ice (484), Maximizer (421), Lofi (348), Distortion (346).
- Effects on groups: Limiter (1717), EQ (1216), Compressor (755), Perform FX (728), Maximizer (728), Filter (690), Lofi (331), Beat Delay (231), Transient Master (226), Reverb (215), Metaverb (191), Saturator (183).
- Master chain: Limiter (791), Maximizer (209), EQ (206), Compressor (174), Transient Master (71), Saturator (22), Lofi (12), Filter (5), Grain Stretch (4), Reverb (3).
- Plug-ins (not internal modules): Massive (1305), Reaktor 6 (320).

### Typical master settings

- **Limiter:** Mode Transparent; Threshold 0.0 dB; Release 1.0 ms; Ceiling -0.3 dB
- **Maximizer:** Amount 20.0 %; Curve 50.0 %; Turbo Off
- **EQ:**  Gain/Freq 630.0 Hz;  Gain/Gain 0.0 dB
- **Compressor:** Mode Classic; Threshold -10.0 dB; Knee 50.0 %; Amount 75.0 %; Attack 0.25 ms; Release 100.0 ms; Gain -3.0 dB

## Arrangement (all genres)

- **Length:** median 7 sections, 41 bars, 1.4 min (814 projects with a timeline).
- **Forms** (consecutive repeats merged): `intro – verse – hook – outro` ×32; `intro – verse – pre-hook – hook – outro` ×21; `intro – verse – hook – bridge – outro` ×14; `intro – other – outro` ×11; `intro – verse – hook` ×11

| Part | Sections | Bars (median, range) | Roles playing (share of those parts) |
|---|---|---|---|
| intro | 615 | 4 (0.25–32) | drums 86 %, synth 37 %, fx 27 %, keys 24 %, bass 23 %, other 14 % |
| hook | 585 | 4 (1–17) | drums 99 %, synth 67 %, bass 66 %, keys 46 %, fx 29 %, other 23 % |
| verse | 560 | 4 (1–16) | drums 99 %, bass 65 %, synth 51 %, keys 36 %, fx 22 %, other 18 % |
| other | 517 | 7 (1–19.75) | drums 94 %, bass 54 %, synth 45 %, fx 33 %, other 32 %, keys 19 % |
| outro | 448 | 4 (1–16) | drums 83 %, synth 44 %, bass 42 %, keys 27 %, fx 24 %, other 16 % |
| main | 328 | 4 (1–32) | drums 99 %, bass 61 %, synth 50 %, keys 33 %, fx 22 %, other 20 % |
| break | 203 | 4 (1–18) | drums 91 %, synth 49 %, bass 40 %, fx 36 %, keys 22 %, other 22 % |
| bridge | 159 | 4 (0.25–16) | drums 95 %, synth 62 %, bass 56 %, keys 44 %, vocal 23 %, fx 22 % |
| drop | 140 | 8 (1–16) | drums 98 %, bass 65 %, synth 55 %, fx 42 %, keys 24 %, other 20 % |
| build | 84 | 8 (1–16) | drums 97 %, synth 53 %, fx 40 %, bass 36 %, keys 32 %, other 19 % |

- **Enters at / plays in share of sections:** drums 0.00 / 100 %; fx 0.00 / 71 %; keys 0.00 / 73 %; loops 0.00 / 78 %; synth 0.00 / 80 %; guitar 0.07 / 64 %; other 0.10 / 71 %; vocal 0.14 / 62 %; bass 0.17 / 75 %; brass 0.20 / 60 %; send fx 0.27 / 25 %; strings 0.33 / 39 %

## Patterns and variation (all genres)

- **Drum patterns:** distinct bars 68 %; last bar varies in 78 %.

| Group role | Patterns per group (median, max) | Pads played (median) | Common pattern names |
|---|---|---|---|
| drums | 4, 31 | 4 | Hook (339), V (213), Intro (201), Outro (119), Verse (116), Drums (113) |
| synth | 3, 21 | 1 | Hook (185), V (93), Outro (85), Intro (82), Verse (58), Bridge (52) |
| other | 1.5, 21 | 1 | Hook (17), Intro (11), Outro (9), Verse (8), Melody (8), Pattern 1 (1) (7) |
| bass | 3, 21 | 1 | Bass (101), Hook (93), V (65), Outro (47), Intro (31), Verse (29) |
| keys | 3, 27 | 1 | Hook (80), V (43), Outro (32), Chords (26), Intro (25), Bridge (12) |
| fx | 2, 14 | 2 | Sfx (57), Hook (38), Fx (28), Intro (22), V (22), Outro (17) |
| vocal | 2, 11 | 1 | Hook (46), V (28), Vocal (20), Intro (20), Outro (18), Vox (16) |
| send fx | 0, 7 | 0 | Bridge Swell (2), Bridge (1), Sweep A (1), Sweep B (1) |
| guitar | 3, 10 | 2 | Guitar (13), Intro (11), Hook (10), Verse (7), Outro (6), V (6) |

## Sounds (all genres)

- **Groups by role:** drums (39 %), synth (14 %), other (10 %), bass (10 %), keys (7 %), fx (7 %), vocal (3 %), send fx (2 %), guitar (1 %), strings (0 %).
- **Plug-in instruments:** Massive (1305), Reaktor 6 (320).
- **Drum kits used most** (named drum groups): Kick Bass (Certified Gold) (5), Perc Olate Kit (Drum State) (5), Phasma Kit (Paradise Rinse) (5), Hats (Void Eclipse) (5), Atmosphero Kit (Deep Matter) (4), Freedom Kit (Echo Versions) (4), SFX Foley Kit (Hexagon Highway) (4), Shaker (London Grit) (4).

| Role | Sources | Most used sounds |
|---|---|---|
| drums | Sampler, one sample (91 %), Audio (2 %), Sampler, multisample (1 %), Massive (1 %) | Acid[120] ILoveTB 1 (Liquid Energy) (12), Acid[120] Saeurelab (Liquid Energy) (8), Acid[120] ILoveTB 2 (Liquid Energy) (7), Acid[134,9] Saurelab (Liquid Energy) (6), ClosedHH Selecta (Anima Ascent) (5), ClosedHH Carnival 1 (Caribbean Current) (5) |
| synth | Sampler, one sample (46 %), Massive (26 %), Sampler, multisample (12 %), Audio (7 %) | Synth[125] Em HorsDoeuvres 1 (The Stereotypes) (13), Massive (Helios Ray) (12), Combo[78] Fm Suite Views 4 (Burnt Hues) (8), Massive (Neon Drive) (8), Chord Keys Gm Klog (Borough Chops) (7), Massive (Drop Squad) (7) |
| other | Sampler, one sample (67 %), Sampler, multisample (13 %), Massive (9 %), Audio (3 %) | Vocal OBaby Talkbox 3 (Sierra Grove) (8), Lick Clav[96] FunkyClavs (Conant Gardens) (6), Riff BallBlaser 5 (Electric Vice) (6), Exor (Hexagon Highway) (5), Bottle LeBrock (Decoded Forms) (4), Massive (Drum State) (4) |
| bass | Sampler, one sample (49 %), Massive (17 %), Sampler, multisample (15 %), Reaktor 6 (8 %) | Massive (Drop Squad) (6), Massive (Helios Ray) (6), Brutal Cutoff (Raw Voltage) (5), Subterranean (Drop Squad) (4), Lick Tines D#m Blue Fusion 1 (Free Form) (4), Bass Brother (Anima Ascent) (3) |
| keys | Sampler, one sample (72 %), Massive (10 %), Sampler, multisample (9 %), Audio (3 %) | Bells[137] Am Inception (Pure Drip) (8), Piano[137] Am Inception (Pure Drip) (8), Synth[125] Em HorsDoeuvres 2 (The Stereotypes) (7), Keys[123] Dm Lyeve 2 (Satin Looks) (7), Guitar[140] Bm CourtsideToo (Sacred Futures) (5), Organ[137] Am Inception (Pure Drip) (4) |
| fx | Sampler, one sample (90 %), Audio (2 %), Massive (2 %), Beat Delay (1 %) | Vox JChant 15 (Concrete Sun) (4), SFX SpanishTown (System Clash) (4), SFX VintageLove 3 (Aquarius Earth) (3), SFX Fairfax (DJ Khalil) (3), SFX FreshFive (Backyard Jams) (3), Katana Shoyu (Concrete Sun) (3) |
| vocal | Sampler, one sample (89 %), Sampler, multisample (5 %), Audio (4 %), Massive (0 %) | Vocals CoolDude  (Hazy Days) (6), Voc Kilo (Mother Board) (4), Vocal Selecta (Anima Ascent) (3), Vox DreadySkank (Caribbean Current) (3), Vocal Locks 2 (Crystal Daggers) (3), Vocal Kompact 1 (London Grit) (3) |
| send fx | Reverb (40 %), Beat Delay (21 %), Input (7 %), Metaverb (6 %) | Beeper (London Grit) (1), Sidechein Kick (Lone Forest) (1) |
| guitar | Sampler, one sample (84 %), Audio (8 %), Sampler, multisample (6 %), Reaktor 6 (1 %) | Guitar[86] D#m Ligeration (Infamous Flow) (15), Chord HeliosRay Dmin9 (Helios Ray) (6), Lick Guitar[96] Sticky 2 (Conant Gardens) (5), Chord MellowGuitars Amin9 (Helios Ray) (3), Lick Guitar[100] CB 13 (Amplified Funk) (2), Lick Guitar[94] CB 6 (Amplified Funk) (2) |
| strings | Sampler, one sample (42 %), Sampler, multisample (30 %), Massive (16 %), Audio (7 %) | Violin Ens Stacc Reverb 2 (Marble Rims) (2), Violin Ens Tremolo Reverb 2 (Marble Rims) (2), Cello Ens Tremolo Reverb 2 (Marble Rims) (2), Synth A Vallila (Rolling Tides) (2), Chord Synth Dm Dayneja 1 (Sacred Futures) (2), Chord Synth Dm Dayneja 2 (Sacred Futures) (2) |

## Effects (all genres)

| Sound role | Most common effects | Most common chains |
|---|---|---|
| melodic | EQ (382), Beat Delay (347), Compressor (285), Filter (230), Reverb (226) | `(none)` (1755); `EQ` (141); `Beat Delay` (122) |
| perc | Reverb (169), EQ (164), Beat Delay (138), Metaverb (137), Compressor (96) | `(none)` (1576); `Reverb` (89); `Metaverb` (85) |
| kick | EQ (410), Transient Master (221), Compressor (201), Maximizer (135), Filter (110) | `(none)` (1400); `EQ` (162); `Compressor` (71) |
| snare | EQ (294), Reverb (183), Transient Master (176), Metaverb (144), Compressor (115) | `(none)` (1384); `EQ` (95); `Reverb` (82) |
| synth | EQ (400), Beat Delay (328), Compressor (317), Filter (259), Metaverb (214) | `(none)` (1000); `EQ` (101); `Compressor` (80) |
| closed hat | EQ (196), Compressor (93), Beat Delay (65), Transient Master (62), Reverb (61) | `(none)` (1457); `EQ` (123); `Compressor` (49) |
| fx | Beat Delay (218), EQ (123), Compressor (87), Reverb (81), Metaverb (72) | `(none)` (1225); `Beat Delay` (115); `EQ` (44) |
| sfx | Beat Delay (130), Metaverb (113), EQ (94), Reverb (71), Grain Delay (66) | `(none)` (1113); `Metaverb` (58); `Beat Delay` (54) |
| other | Beat Delay (202), EQ (151), Metaverb (126), Compressor (108), Filter (102) | `(none)` (739); `Beat Delay` (66); `EQ` (31) |
| keys | EQ (179), Compressor (135), Beat Delay (125), Reverb (98), Filter (90) | `(none)` (721); `Compressor` (45); `EQ` (41) |
| cymbal | EQ (105), Beat Delay (79), Metaverb (65), Reverb (63), Compressor (60) | `(none)` (831); `EQ` (42); `Beat Delay` (39) |
| bass | Compressor (307), EQ (265), Chorus (112), Filter (101), Saturator (97) | `(none)` (540); `Compressor` (60); `Compressor → EQ` (36) |
| clap | EQ (133), Reverb (112), Metaverb (99), Compressor (61), Transient Master (53) | `(none)` (644); `Metaverb` (68); `Reverb` (49) |
| other pad | EQ (164), Beat Delay (74), Reverb (64), Compressor (63), Filter (62) | `(none)` (629); `EQ` (54); `Metaverb` (26) |
| open hat | EQ (94), Reverb (40), Beat Delay (39), Metaverb (36), Transient Master (24) | `(none)` (777); `EQ` (49); `Reverb` (27) |
| vocal | Beat Delay (135), Reverb (61), Metaverb (56), Compressor (44), Filter (42) | `(none)` (365); `Beat Delay` (50); `Beat Delay → Metaverb` (23) |
| shaker | EQ (65), Compressor (45), Reverb (37), Beat Delay (31), Metaverb (20) | `(none)` (438); `EQ` (29); `Reverb` (17) |
| tom | EQ (37), Compressor (24), Reverb (21), Beat Delay (17), Transient Master (16) | `(none)` (439); `EQ` (18); `Compressor` (11) |
| guitar | Beat Delay (35), EQ (31), Metaverb (30), Compressor (20), Reverb (16) | `(none)` (257); `Beat Delay` (14); `Metaverb` (11) |
| send fx | Compressor (24), EQ (22), Filter (12), Reverb (8), Limiter (6) | `(none)` (185); `EQ` (9); `Metaverb` (5) |
| loops | Filter (20), EQ (14), Reverb (12), Beat Delay (8), Compressor (8) | `(none)` (171); `Filter → Reverb` (6); `Beat Delay` (6) |
| fill | EQ (14), Metaverb (8), Beat Delay (8), Transient Master (6), Filter (6) | `(none)` (148); `Metaverb` (5); `EQ` (5) |
| brass | EQ (17), Reverb (11), Beat Delay (11), Compressor (8), Metaverb (7) | `(none)` (47); `EQ` (8); `Metaverb` (5) |
| strings | EQ (12), Reverb (12), Compressor (10), Beat Delay (9), Reverb (Legacy) (7) | `(none)` (43); `Reverb` (8); `Compressor` (3) |

| Group role | Group chains |
|---|---|
| bass | `(none)` (363); `Limiter` (30); `Maximizer` (19) |
| brass | `(none)` (16); `EQ` (3); `EQ → Compressor → Limiter` (3) |
| drums | `(none)` (755); `Limiter` (228); `Maximizer` (140) |
| fx | `(none)` (336); `Limiter` (13); `EQ` (12) |
| guitar | `(none)` (32); `Limiter` (8); `EQ` (4) |
| keys | `(none)` (274); `Limiter` (23); `EQ` (21) |
| loops | `(none)` (19); `Filter` (3); `Perform FX → Limiter` (2) |
| other | `(none)` (500); `Limiter` (24); `Perform FX` (16) |
| send fx | `(none)` (118); `Filter → Reverb → Compressor` (4); `Filter → Grain Delay → Compressor` (4) |
| strings | `(none)` (39); `Perform FX` (2); `EQ` (2) |
| synth | `(none)` (575); `Limiter` (55); `Perform FX` (20) |
| vocal | `(none)` (127); `Limiter` (14); `EQ` (8) |

## Melodic writing (all genres)

| Role | Range | Length (16ths, median / middle half) | Onsets per bar | Polyphony 1/2/3/4/5+ | Chords |
|---|---|---|---|---|---|
| bass | Eb2–D3 | 1 / 0.92–2 | 3.5 | 96/2/0/0/0 % | 3-note other (32 %), major (16 %), minor (12 %), power (5th) (5 %), 2-note other (5 %) |
| keys | Bb2–Bb3 | 1 / 0.68–3.5 | 2.5 | 71/10/6/5/5 % | minor (18 %), major (12 %), m9 (7 %), maj7 (6 %), m(add9) (5 %) |
| synth | B2–B3 | 1 / 0.88–2.1 | 2.5 | 84/6/3/3/1 % | minor (32 %), major (16 %), 3-note other (9 %), minor (inversion) (5 %), major (inversion) (4 %) |
| guitar | C3–F3 | 1 / 0.62–1.2 | 3 | 98/1/0/0/0 % | (too few chords) |
| strings | D3–E4 | 0.89 / 0.62–1.6 | 1.5 | 75/21/1/0/0 % | major (58 %), minor (22 %), 3-note other (4 %), power (5th) (4 %), maj7 (4 %) |
| brass | C3–F#3 | 0.89 / 0.59–1.5 | 1 | 81/2/10/0/6 % | minor (inversion) (60 %), minor (18 %), major (inversion) (9 %), major (9 %), power (5th) (1 %) |
| vocal | Bb2–F3 | 1 / 0.51–2.1 | 1.8 | 89/2/8/0/0 % | minor (95 %), diminished (2 %), major (2 %) |

- **Example voicings:** bass: C2 D2 E2 B2 F#3 Ab3, A2 C#3 F#3 A3, C#2 E2 B2 Eb3; keys: B1 A2 Eb3 G3, F#0 Bb0 C#1 F1, F#0 Bb0 C#1 F1; synth: Ab2 C3 Eb3 Ab3, F0 A2 D3 E3 G3, C2 C3 Eb3 G3; strings: F#1 A1 C#2 F#2, Ab1 B1 E2 Ab2, A1 C#2 E2 A2; brass: A1 A2 A3 E4 A4, A1 A2 A3 E4 A4, D3 F3 Bb3 D4 F4 Bb4

## Typical settings per role and module (all genres)

- **kick · EQ** (410): Low 83 % of uses (55 % boosts, median +1.6 dB at 84.3 Hz); Low Mid 43 % of uses (53 % boosts, median +0.4 dB at 414.7 Hz); High Mid 30 % of uses (62 % boosts, median +2 dB at 1970 Hz); High 34 % of uses (45 % boosts, median -1.6 dB at 2610 Hz)
- **synth · EQ** (400): Low 61 % of uses (8 % boosts, median -8.8 dB at 248 Hz); Low Mid 42 % of uses (22 % boosts, median -2.8 dB at 630 Hz); High Mid 43 % of uses (63 % boosts, median +1.6 dB at 1970 Hz); High 49 % of uses (75 % boosts, median +3.6 dB at 2610 Hz)
- **melodic · EQ** (382): Low 62 % of uses (18 % boosts, median -6.8 dB at 248 Hz); Low Mid 46 % of uses (21 % boosts, median -3 dB at 526.3 Hz); High Mid 39 % of uses (60 % boosts, median +2 dB at 1970 Hz); High 40 % of uses (59 % boosts, median +2.4 dB at 2610 Hz)
- **melodic · Beat Delay** (347): Time 3 /16; Offset 0; Feedback 52 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 50 %; Mix 25 %
- **synth · Beat Delay** (328): Time 3 /16; Offset 0; Feedback 56.5 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 50 %; Mix 26 %
- **synth · Compressor** (317): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **bass · Compressor** (307): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **snare · EQ** (294): Low 47 % of uses (14 % boosts, median -6.4 dB at 248 Hz); Low Mid 40 % of uses (42 % boosts, median -1.6 dB at 630 Hz); High Mid 52 % of uses (73 % boosts, median +2.4 dB at 1970 Hz); High 61 % of uses (79 % boosts, median +2.8 dB at 2610 Hz)
- **melodic · Compressor** (285): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **bass · EQ** (265): Low 76 % of uses (36 % boosts, median -3.2 dB at 88.95 Hz); Low Mid 51 % of uses (45 % boosts, median -0.8 dB at 593.3 Hz); High Mid 29 % of uses (75 % boosts, median +3.2 dB at 1970 Hz); High 38 % of uses (63 % boosts, median +2 dB at 2610 Hz)
- **synth · Filter** (259): Mode LP; Cutoff 308.1 Hz; Resonance 44.5 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **melodic · Filter** (230): Mode LP; Cutoff 308.1 Hz; Resonance 35 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **melodic · Reverb** (226): Mode Room; Reverb Time 1.7 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 18.75 %
- **kick · Transient Master** (221): Input Gain 0 dB; Attack 22 %; Sustain 0 %; Limit On
- **fx · Beat Delay** (218): Time 3 /16; Offset 0; Feedback 67 %; Crossover 26.5 %; Color 50 %; Split 25 %; Stereo 50 %; Mix 42 %
- **synth · Metaverb** (214): Size 61 %; Low 50 %; High 50 %; Pan C; Mix 33.7 %
- **other · Beat Delay** (202): Time 3 /16; Offset 0; Feedback 61.5 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 50 %; Mix 28 %
- **kick · Compressor** (201): Mode Classic; Threshold -11.8 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **closed hat · EQ** (196): Low 54 % of uses (1 % boosts, median -14.4 dB at 248 Hz); Low Mid 32 % of uses (15 % boosts, median -6 dB at 630 Hz); High Mid 44 % of uses (55 % boosts, median +1.6 dB at 1970 Hz); High 66 % of uses (68 % boosts, median +3.2 dB at 2610 Hz)
- **snare · Reverb** (183): Mode Room; Reverb Time 1 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 11 %
- **synth · Reverb** (180): Mode Room; Reverb Time 2.2 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 21.5 %
- **keys · EQ** (179): Low 69 % of uses (8 % boosts, median -8.4 dB at 248 Hz); Low Mid 58 % of uses (30 % boosts, median -3.2 dB at 604.2 Hz); High Mid 46 % of uses (67 % boosts, median +2.8 dB at 1970 Hz); High 58 % of uses (79 % boosts, median +4 dB at 2610 Hz)
- **snare · Transient Master** (176): Input Gain 0 dB; Attack 24 %; Sustain 0 %; Limit On
- **perc · Reverb** (169): Mode Room; Reverb Time 1.2 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 20 %
- **other pad · EQ** (164): Low 60 % of uses (11 % boosts, median -10 dB at 248 Hz); Low Mid 40 % of uses (21 % boosts, median -4 dB at 630 Hz); High Mid 34 % of uses (55 % boosts, median +1.2 dB at 1970 Hz); High 56 % of uses (52 % boosts, median +1.2 dB at 2610 Hz)
- **perc · EQ** (164): Low 62 % of uses (8 % boosts, median -10.4 dB at 248 Hz); Low Mid 34 % of uses (29 % boosts, median -3.2 dB at 630 Hz); High Mid 45 % of uses (54 % boosts, median +1.6 dB at 1970 Hz); High 50 % of uses (63 % boosts, median +2 dB at 2610 Hz)
- **melodic · Metaverb** (157): Size 60 %; Low 50 %; High 50 %; Pan C; Mix 31 %
- **other · EQ** (151): Low 75 % of uses (12 % boosts, median -8.45 dB at 248 Hz); Low Mid 41 % of uses (23 % boosts, median -4.4 dB at 630 Hz); High Mid 41 % of uses (69 % boosts, median +3.25 dB at 1970 Hz); High 54 % of uses (72 % boosts, median +3.2 dB at 2610 Hz)
- **snare · Metaverb** (144): Size 50 %; Low 50 %; High 50 %; Pan C; Mix 18 %
- **perc · Beat Delay** (138): Time 3 /16; Offset 0; Feedback 50 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 42 %; Mix 28 %
- **perc · Metaverb** (137): Size 50 %; Low 50 %; High 50 %; Pan C; Mix 25 %
- **kick · Maximizer** (135): Amount 40 %; Curve 50 %; Turbo Off
- **vocal · Beat Delay** (135): Time 3 /16; Offset 0; Feedback 60.9 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 0 %; Mix 30 %
- **keys · Compressor** (135): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **clap · EQ** (133): Low 48 % of uses (13 % boosts, median -8 dB at 248 Hz); Low Mid 39 % of uses (48 % boosts, median -0.6 dB at 630 Hz); High Mid 55 % of uses (66 % boosts, median +1.6 dB at 1970 Hz); High 69 % of uses (67 % boosts, median +2.8 dB at 2610 Hz)
- **synth · Chorus** (132): Rate 48 %; Amount 50 %; Mix 31.5 %
- **sfx · Beat Delay** (130): Time 3 /16; Offset 0; Feedback 70 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 50 %; Mix 48 %
- **other · Metaverb** (126): Size 53 %; Low 50 %; High 50 %; Pan C; Mix 31.3 %
- **keys · Beat Delay** (125): Time 3 /16; Offset 0; Feedback 54 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 52 %; Mix 23 %
- **fx · EQ** (123): Low 69 % of uses (5 % boosts, median -11.8 dB at 248 Hz); Low Mid 42 % of uses (25 % boosts, median -4.4 dB at 630 Hz); High Mid 34 % of uses (65 % boosts, median +2.4 dB at 1970 Hz); High 47 % of uses (63 % boosts, median +2.8 dB at 2610 Hz)
- **snare · Compressor** (115): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **sfx · Metaverb** (113): Size 52 %; Low 50 %; High 50 %; Pan C; Mix 32 %
- **clap · Reverb** (112): Mode Room; Reverb Time 1 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 14 %
- **bass · Chorus** (112): Rate 47 %; Amount 50 %; Mix 29 %
- **kick · Filter** (110): Mode LP; Cutoff 12.5 kHz; Resonance 0 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **melodic · Chorus** (108): Rate 50 %; Amount 50 %; Mix 49.5 %
- **other · Compressor** (108): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **cymbal · EQ** (105): Low 60 % of uses (3 % boosts, median -15.55 dB at 248 Hz); Low Mid 40 % of uses (4 % boosts, median -6.6 dB at 630 Hz); High Mid 48 % of uses (31 % boosts, median -3.6 dB at 1970 Hz); High 63 % of uses (82 % boosts, median +3.6 dB at 3521.2 Hz)
- **other · Filter** (102): Mode LP; Cutoff 335.1 Hz; Resonance 48.6 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **bass · Filter** (101): Mode LP; Cutoff 220 Hz; Resonance 33.2 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **kick · Saturator** (100): Mode Classic; Input 25 %; Contour 72 %; Drive 34 %; Charge 59 %; Overload Off; Bypass Off; Bass 80 %
- **clap · Metaverb** (99): Size 50 %; Low 50 %; High 50 %; Pan C; Mix 23 %
- **keys · Reverb** (98): Mode Room; Reverb Time 1.85 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Softness 90 %; Pre Delay 0 ms; Mix 26.8 %
- **bass · Saturator** (97): Mode Classic; Input 25 %; Contour 75 %; Drive 44 %; Charge 44 %; Overload Off; Bypass Off; Bass 80 %
- **perc · Compressor** (96): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **open hat · EQ** (94): Low 59 % of uses (3 % boosts, median -10.4 dB at 248 Hz); Low Mid 35 % of uses (15 % boosts, median -5.6 dB at 630 Hz); High Mid 43 % of uses (53 % boosts, median +1.2 dB at 1970 Hz); High 62 % of uses (59 % boosts, median +2.4 dB at 2610 Hz)
- **sfx · EQ** (94): Low 69 % of uses (6 % boosts, median -14.2 dB at 248 Hz); Low Mid 31 % of uses (36 % boosts, median -3.4 dB at 630 Hz); High Mid 32 % of uses (67 % boosts, median +2.8 dB at 1970 Hz); High 44 % of uses (64 % boosts, median +2.2 dB at 2610 Hz)
- **closed hat · Compressor** (93): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **keys · Filter** (90): Mode LP; Cutoff 407.6 Hz; Resonance 26.5 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 38.2 %
- **fx · Compressor** (87): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **keys · Metaverb** (85): Size 55 %; Low 50 %; High 50 %; Pan C; Mix 29 %
- **melodic · Grain Delay** (85): Pitch 0; Size 31 %; Jitter 0 %; Reverse Off; Space 16 %; Density 25 %; Mod 0 %; Mix 50 %
- **melodic · Saturator** (81): Mode Classic; Input 25 %; Contour 75 %; Drive 50 %; Charge 50 %; Overload Off; Bypass Off; Bass 80 %
- **other · Reverb** (81): Mode Room; Reverb Time 2 s; Room Size 22.5 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 22 %
- **fx · Reverb** (81): Mode Room; Reverb Time 3 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 30 %
- **synth · Grain Delay** (81): Pitch 0; Size 35 %; Jitter 0 %; Reverse Off; Space 13 %; Density 25 %; Mod 0 %; Mix 51 %
- **cymbal · Beat Delay** (79): Time 3 /16; Offset 0; Feedback 68 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 26 %; Mix 38 %
- **snare · Beat Delay** (78): Time 3 /16; Offset 0; Feedback 50 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 0 %; Mix 24 %
- **perc · Filter** (76): Mode LP; Cutoff 408.8 Hz; Resonance 50 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **synth · Saturator** (76): Mode Classic; Charge 53 %; Overload Off; Drive 50 %; Bypass Off; Bass 80 %; Treble 80 %; Gain 0 dB
- **other pad · Beat Delay** (74): Time 3 /16; Offset 0; Feedback 61 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 39 %; Mix 25.5 %
- **fx · Metaverb** (72): Size 68 %; Low 50 %; High 50 %; Pan C; Mix 46 %
- **sfx · Reverb** (71): Mode Hall; Reverb Time 3.1 s; Room Size 21.5 %; Damping 50 %; Modulation 40 %; Diffusion 80 %; Pre Delay 0 ms; Mix 32 %
- **fx · Filter** (66): Mode LP; Cutoff 2 kHz; Resonance 44 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **sfx · Grain Delay** (66): Pitch 0; Size 35 %; Jitter 0 %; Reverse Off; Space 20 %; Density 25 %; Mod 0 %; Mix 68.5 %
- **shaker · EQ** (65): Low 78 % of uses (0 % boosts, median -14.4 dB at 248 Hz); Low Mid 40 % of uses (11 % boosts, median -9.9 dB at 630 Hz); High Mid 46 % of uses (53 % boosts, median +0.4 dB at 1970 Hz); High 60 % of uses (74 % boosts, median +3.2 dB at 2610 Hz)
- **cymbal · Metaverb** (65): Size 64 %; Low 50 %; High 59 %; Pan C; Mix 36 %
- **bass · Distortion** (65): Mode Analog; Drive 25 %; Color 25 %; Feedback 25 %; Tone 89 %; Tone Mod 0 %; Mix 50 %; Gate On
- **closed hat · Beat Delay** (65): Time 3 /16; Offset 0; Feedback 46 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 50 %; Mix 23 %
- **other pad · Reverb** (64): Mode Room; Reverb Time 1 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Softness 90 %; Pre Delay 0 ms; Mix 18 %
- **bass · Maximizer** (63): Amount 48 %; Curve 50 %; Turbo Off
- **other pad · Compressor** (63): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **cymbal · Reverb** (63): Mode Room; Reverb Time 2.2 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 34 %
- **closed hat · Transient Master** (62): Input Gain 0 dB; Attack 10.7 %; Sustain -5 %; Limit On
- **other pad · Filter** (62): Mode LP; Cutoff 364.5 Hz; Resonance 26.5 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **bass · Beat Delay** (62): Time 3 /16; Offset 0; Feedback 50 %; Crossover 25 %; Color 50 %; Split 40 %; Stereo 62 %; Mix 18 %
- **clap · Compressor** (61): Mode Classic; Threshold -13.5 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **closed hat · Reverb** (61): Mode Room; Reverb Time 1 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 15 %
- **vocal · Reverb** (61): Mode Room; Reverb Time 2.2 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 26 %
- **snare · Filter** (60): Mode LP; Cutoff 503.1 Hz; Resonance 29.7 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **cymbal · Compressor** (60): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **fx · Grain Delay** (59): Pitch 0; Size 30 %; Jitter 0 %; Reverse Off; Space 26 %; Density 25 %; Mod 0 %; Mix 56 %
- **snare · Saturator** (58): Mode Classic; Input 25 %; Contour 75 %; Drive 50 %; Charge 50 %; Overload Off; Bypass Off; Bass 80 %
- **synth · Reverb (Legacy)** (58): Room General; Size 69.5 %; Low 50 %; High 50 %; Pan C; Stereo 58 %; Freeze Off; Mix 40.15 %
- **other · Grain Delay** (57): Pitch 0; Size 28 %; Jitter 0 %; Reverse Off; Space 13 %; Density 25 %; Mod 0 %; Mix 41 %
- **synth · Ice** (56): Color 75 %; Ice 75 %; Size 50 %; Mix 27.5 %
- **vocal · Metaverb** (56): Size 60.7 %; Low 43 %; High 56.5 %; Pan C; Mix 24.05 %
- **bass · Metaverb** (55): Size 42 %; Low 50 %; High 50 %; Pan C; Mix 24 %
- **perc · Ice** (54): Color 75 %; Ice 53.5 %; Size 50 %; Mix 27 %
- **synth · Limiter** (54): Mode Transparent; Threshold 0 dB; Release 1 ms; Ceiling -0.3 dB
- **clap · Transient Master** (53): Input Gain 0 dB; Attack 26 %; Sustain 0 %; Limit On
- **other pad · Metaverb** (53): Size 50 %; Low 50 %; High 50 %; Pan C; Mix 26 %
- **sfx · Filter** (52): Mode LP; Cutoff 344.6 Hz; Resonance 50 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **snare · Reverb (Legacy)** (52): Room General; Size 50 %; Low 50 %; High 50 %; Pan C; Stereo 62 %; Freeze Off; Mix 14.5 %
- **perc · Reverb (Legacy)** (51): Room General; Size 49 %; Low 50 %; High 50 %; Pan C; Stereo 0 %; Freeze Off; Mix 25 %
- **perc · Grain Delay** (51): Pitch 0; Size 25 %; Jitter 0 %; Reverse Off; Space 12 %; Density 25 %; Mod 0 %; Mix 50 %
- **kick · Limiter** (50): Mode Transparent; Threshold -7.45 dB; Release 1 ms; Ceiling -0.3 dB
- **synth · Lofi** (50): SR 20 kHz; Bits 10; Smooth 100 %; Stereo 100 %; Mix 41.5 %
- **other · Chorus** (50): Rate 50 %; Amount 50 %; Mix 33.5 %
- **melodic · Lofi** (50): SR 20 kHz; Bits 10; Smooth 100 %; Stereo 100 %; Mix 92.5 %
- **melodic · Distortion** (49): Mode Mulholland; Saturation 28 %; Bass 100 %; Tone 88 %; Focus Off; Definition 50 %; Mix 50 %; Drive 25 %
- **bass · Reverb** (48): Mode Room; Reverb Time 1 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 14.5 %
- **closed hat · Filter** (47): Mode HP; Cutoff 2.3 kHz; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Resonance 40 %
- **keys · Chorus** (46): Rate 50 %; Amount 44.5 %; Mix 50 %
- **closed hat · Metaverb** (46): Size 48.5 %; Low 45 %; High 50 %; Pan C; Mix 17.5 %
- **shaker · Compressor** (45): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **melodic · Ice** (45): Color 75 %; Ice 71 %; Size 50 %; Mix 25 %
- **melodic · Reverb (Legacy)** (45): Room General; Size 50 %; Low 50 %; High 50 %; Pan C; Stereo 62 %; Freeze Off; Mix 25.8 %
- **other pad · Grain Delay** (45): Pitch 0; Size 31 %; Jitter 0 %; Reverse Off; Space 7 %; Density 25 %; Mod 0 %; Mix 47 %
- **vocal · Compressor** (44): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **bass · Limiter** (44): Mode Transparent; Threshold 0 dB; Release 1 ms; Ceiling -0.3 dB
- **keys · Grain Delay** (44): Pitch 0; Size 34.5 %; Jitter 1 %; Reverse Off; Space 24.5 %; Density 25 %; Mod 0 %; Mix 31.25 %
- **synth · Maximizer** (42): Amount 40.5 %; Curve 50 %; Turbo Off
- **vocal · Filter** (42): Mode LP; Cutoff 507.3 Hz; Resonance 50 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **other pad · Saturator** (41): Mode Classic; Input 25 %; Contour 75 %; Drive 50 %; Charge 61 %; Overload Off; Bypass Off; Bass 80 %
- **clap · Reverb (Legacy)** (40): Room General; Size 50 %; Low 50 %; High 50 %; Pan C; Stereo 0 %; Freeze Off; Mix 16.5 %
- **sfx · Compressor** (40): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **open hat · Reverb** (40): Mode Room; Reverb Time 1.6 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 16 %
- **other · Ice** (40): Color 62.6 %; Ice 39.5 %; Size 50 %; Mix 26.5 %
- **open hat · Beat Delay** (39): Time 3 /16; Offset 0; Feedback 50 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 48 %; Mix 27 %
- **kick · Distortion** (38): Mode Mulholland; Saturation 25 %; Bass 100 %; Tone 75 %; Focus Off; Definition 50 %; Mix 50 %; Drive 25 %
- **melodic · Phaser** (37): Frequency 50 %; Feedback 50 %; 8Pole Off; Amount 50 %; Source LFO Sync; Speed 1 /2; Stereo 50 %; Mix 37 %
- **vocal · EQ** (37): Low 51 % of uses (5 % boosts, median -10.4 dB at 248 Hz); Low Mid 40 % of uses (33 % boosts, median -3.2 dB at 630 Hz); High Mid 32 % of uses (58 % boosts, median +2 dB at 1970 Hz); High 72 % of uses (62 % boosts, median +1.6 dB at 2610 Hz)
- **perc · Transient Master** (37): Input Gain 0 dB; Attack 26 %; Sustain 0 %; Limit On
- **shaker · Reverb** (37): Mode Room; Reverb Time 1 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 8 %
- **tom · EQ** (37): Low 62 % of uses (26 % boosts, median -5.2 dB at 153.6 Hz); Low Mid 32 % of uses (33 % boosts, median -2.4 dB at 201.8 Hz); High Mid 40 % of uses (100 % boosts, median +3.2 dB at 1970 Hz); High 29 % of uses (72 % boosts, median +2 dB at 2610 Hz)
- **cymbal · Filter** (36): Mode HP; Cutoff 2.2 kHz; Resonance 22 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **open hat · Metaverb** (36): Size 50 %; Low 50 %; High 50 %; Pan C; Mix 30 %
- **keys · Saturator** (36): Mode Classic; Input 25 %; Contour 34 %; Drive 20 %; Charge 55.15 %; Overload Off; Bypass Off; Bass 60 %
- **melodic · Cabinet** (36): Cabinet A 2x12; Microphone Dy 57; Distance 0 %; Mix 100 %
- **fx · Ice** (36): Color 75 %; Ice 75 %; Size 50 %; Mix 50 %
- **guitar · Beat Delay** (35): Time 3 /16; Offset 0; Feedback 62.3 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 60 %; Mix 15.3 %
- **synth · Distortion** (34): Mode Analog; Drive 34 %; Color 52 %; Feedback 25 %; Tone 83 %; Tone Mod 0 %; Mix 66.5 %; Gate On
- **other · Cabinet** (34): Cabinet A 2x12; Microphone Dy 57; Distance 0 %; Mix 100 %
- **snare · Ice** (34): Color 74.5 %; Ice 57.5 %; Size 50 %; Mix 16.5 %
- **bass · Grain Delay** (34): Pitch 0; Size 25 %; Jitter 0 %; Reverse Off; Space 13.65 %; Density 25 %; Mod 0 %; Mix 29.55 %
- **clap · Beat Delay** (33): Time 3 /16; Offset 0; Feedback 54 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 0 %; Mix 26 %
- **snare · Maximizer** (32): Amount 50 %; Curve 50 %; Turbo Off
- **perc · Reflex** (32): Color 50 %; Smooth 75 %; Size 25 %; Mix 20.5 %
- **guitar · EQ** (31): Low 67 % of uses (9 % boosts, median -7.6 dB at 248 Hz); Low Mid 48 % of uses (40 % boosts, median -0.4 dB at 630 Hz); High Mid 48 % of uses (60 % boosts, median +3.2 dB at 1970 Hz); High 54 % of uses (76 % boosts, median +4.8 dB at 2610 Hz)
- **shaker · Beat Delay** (31): Time 3 /16; Offset 0; Feedback 50 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 0 %; Mix 18 %
- **other pad · Transient Master** (31): Input Gain 0 dB; Attack 14 %; Sustain 0 %; Limit On
- **guitar · Metaverb** (30): Size 50 %; Low 50 %; High 50 %; Pan C; Mix 22 %
- **snare · Reflex** (29): Color 50 %; Smooth 75 %; Size 25 %; Mix 16 %
- **keys · Reverb (Legacy)** (29): Room General; Size 63 %; Low 50 %; High 50 %; Pan C; Stereo 64 %; Freeze Off; Mix 38 %
- **keys · Lofi** (29): SR 20 kHz; Bits 10; Smooth 100 %; Stereo 100 %; Mix 50 %
- **other · Distortion** (29): Mode Analog; Drive 26 %; Color 27.5 %; Feedback 25 %; Tone 86 %; Tone Mod 0 %; Mix 52 %; Gate On
- **kick · Reverb** (28): Mode Room; Decay 3 %; Low Shelf 0 dB; Hi Damp 8 %; Pre Delay 0 ms; Mix 13 %; Reverb Time 0.9 s; Room Size 20 %
- **closed hat · Flanger** (28): Frequency 50 %; Feedback 50 %; Invert Off; Amount 75 %; Source LFO; Speed 1 Hz; Stereo 50 %; Mix 16.6 %
- **closed hat · Phaser** (28): Frequency 50 %; Feedback 50 %; 8Pole Off; Amount 50 %; Source LFO Sync; Speed 1 /2; Stereo 50 %; Mix 32.3 %
- **perc · Phaser** (28): Frequency 50 %; Feedback 50 %; 8Pole Off; Amount 50 %; Source LFO Sync; Speed 1 /2; Stereo 50 %; Mix 38 %
- **cymbal · Ice** (28): Color 75 %; Ice 75 %; Size 50 %; Mix 30.5 %
- **clap · Saturator** (28): Mode Classic; Charge 69 %; Overload Off; Drive 50 %; Bypass Off; Bass 80 %; Treble 80 %; Gain 0 dB
- **melodic · Transient Master** (28): Input Gain 0 dB; Attack 36 %; Sustain 0 %; Limit On
- **closed hat · Chorus** (27): Rate 50 %; Amount 50 %; Mix 50 %
- **closed hat · Lofi** (27): SR 20 kHz; Bits 10; Smooth 100 %; Stereo 100 %; Mix 100 %
- **other · Saturator** (27): Mode Classic; Input 25 %; Contour 75 %; Drive 48 %; Charge 37 %; Overload Off; Bypass Off; Bass 59.5 %
- **other pad · Ice** (26): Color 63.5 %; Ice 52 %; Size 50 %; Mix 14 %
- **perc · Saturator** (26): Mode Classic; Input 25 %; Contour 75 %; Drive 50 %; Charge 50 %; Overload Off; Bypass Off; Bass 80 %
- **bass · Lofi** (26): SR 18.8 kHz; Bits 10; Smooth 100 %; Stereo 100 %; Mix 67 %
- **closed hat · Reverb (Legacy)** (26): Room General; Size 39 %; Low 50 %; High 50 %; Pan C; Stereo 0 %; Freeze Off; Mix 16 %
- **other pad · Reverb (Legacy)** (26): Room General; Size 49 %; Low 50 %; High 50 %; Pan C; Stereo 78 %; Freeze Off; Mix 23 %
- **sfx · Ice** (26): Color 62 %; Ice 75 %; Size 50 %; Mix 27 %
- **synth · Flanger** (26): Frequency 50 %; Feedback 50 %; Invert Off; Amount 75 %; Source LFO; Speed 1 Hz; Stereo 50 %; Mix 28 %
- **perc · Chorus** (25): Rate 50 %; Amount 50 %; Mix 34 %
- **melodic · Maximizer** (25): Amount 45 %; Curve 50 %; Turbo Off
- **keys · Ice** (25): Color 71.5 %; Ice 67 %; Size 53.9 %; Mix 47.9 %
- **perc · Flanger** (25): Frequency 50 %; Feedback 50 %; Invert Off; Amount 70 %; Source LFO; Speed 1 Hz; Stereo 50 %; Mix 50 %

### On groups

- **drums group · Limiter** (1080): Mode Transparent; Threshold -2.9 dB; Release 1 ms; Ceiling -0.3 dB
- **drums group · EQ** (653): Low 56 % of uses (56 % boosts, median +0.8 dB at 120.8 Hz); Low Mid 61 % of uses (14 % boosts, median -2 dB at 439.7 Hz); High Mid 69 % of uses (52 % boosts, median +0.8 dB at 2657.9 Hz); High 74 % of uses (91 % boosts, median +2.4 dB at 2610 Hz)
- **drums group · Maximizer** (490): Amount 24 %; Curve 26 %; Turbo Off
- **drums group · Perform FX** (420): Mode Stutter; Engage Off; Frequency 622.3 Hz; Type LP; Resonance 40 %; Min. Freq 14.6 Hz; Max. Freq 26.6 kHz; Saturation 15 dB
- **drums group · Filter** (392): Mode LP; Cutoff 12.5 kHz; Resonance 18 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **drums group · Compressor** (365): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **synth group · Limiter** (191): Mode Transparent; Threshold -2.6 dB; Release 1 ms; Ceiling -0.3 dB
- **drums group · Lofi** (184): SR 20 kHz; Bits 10; Smooth 100 %; Stereo 100 %; Mix 0 %
- **drums group · Transient Master** (168): Input Gain 0 dB; Attack 13 %; Sustain 0 %; Limit On
- **synth group · EQ** (146): Low 48 % of uses (26 % boosts, median -3.6 dB at 163 Hz); Low Mid 67 % of uses (16 % boosts, median -2 dB at 439.7 Hz); High Mid 51 % of uses (70 % boosts, median +2 dB at 1970 Hz); High 54 % of uses (92 % boosts, median +2.8 dB at 2610 Hz)
- **bass group · EQ** (125): Low 75 % of uses (54 % boosts, median +0.8 dB at 91.7 Hz); Low Mid 57 % of uses (27 % boosts, median -2 dB at 439.7 Hz); High Mid 45 % of uses (64 % boosts, median +1.6 dB at 1970 Hz); High 52 % of uses (83 % boosts, median +2.4 dB at 2610 Hz)
- **bass group · Limiter** (125): Mode Transparent; Threshold -2 dB; Release 1 ms; Ceiling -0.3 dB
- **drums group · Saturator** (113): Mode Tape; Input 5.1 dB; Contour 20 k; Drive 16 %; Charge 50 %; Overload Off; Bypass Off; Bass 80 %
- **drums group · Beat Delay** (109): Time 3 /16; Offset 0; Feedback 50 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 0 %; Mix 0 %
- **drums group · Ice** (105): Color 75 %; Ice 32 %; Size 28 %; Mix 0 %
- **drums group · Metaverb** (102): Size 50 %; Low 50 %; High 50 %; Pan C; Mix 2.5 %
- **synth group · Compressor** (99): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 61 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **drums group · Grain Delay** (98): Pitch 0; Size 25 %; Jitter 0 %; Reverse Off; Space 8 %; Density 25 %; Mod 0 %; Mix 0 %
- **bass group · Compressor** (93): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 63 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **drums group · Reverb** (93): Mode Room; Reverb Time 1 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 6 %
- **synth group · Perform FX** (93): Mode Stutter; Engage Off; Length 1 /16; TS Assign Length; Gate 100 %; Pitch 50 %; Direction Both; Quantize On
- **synth group · Filter** (92): Mode LP; Cutoff 197 Hz; Resonance 37 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **keys group · EQ** (88): Low 60 % of uses (24 % boosts, median -3 dB at 183.8 Hz); Low Mid 50 % of uses (11 % boosts, median -2 dB at 453.15 Hz); High Mid 57 % of uses (58 % boosts, median +1.2 dB at 1970 Hz); High 67 % of uses (76 % boosts, median +2.4 dB at 2610 Hz)
- **drums group · Grain Stretch** (84): On Off; Stretch 50 %; Loop 32; Pitch 100 %; Link Off; Size 25 %; Mix 100 %
- **drums group · Flanger** (80): Frequency 50 %; Feedback 50 %; Invert Off; Amount 75 %; Source LFO; Shape 50 %; Stereo 50 %; Mix 0 %
- **keys group · Limiter** (76): Mode Transparent; Threshold -2.75 dB; Release 1 ms; Ceiling -0.3 dB
- **other group · Limiter** (70): Mode Transparent; Threshold -2.05 dB; Release 1 ms; Ceiling -0.3 dB
- **drums group · Phaser** (70): Frequency 50 %; Feedback 50 %; 8Pole Off; Amount 50 %; Source LFO Sync; Shape 55 %; Stereo 50 %; Mix 0 %
- **keys group · Compressor** (66): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **fx group · Limiter** (62): Mode Transparent; Threshold -2 dB; Release 1 ms; Ceiling -0.3 dB
- **drums group · Reverb (Legacy)** (60): Room General; Size 33.5 %; Low 50 %; High 50 %; Pan C; Stereo 80 %; Freeze Off; Mix 0.7 %
- **synth group · Maximizer** (58): Amount 27 %; Curve 37.5 %; Turbo Off
- **bass group · Perform FX** (58): Mode Filter; Engage Off; Position 233.1 ms; Delay Time 55 %; Feedback 79.2 %; Freq Shift 0 Hz; Wet Level 27.5 %; Length 1 /16
- **other group · EQ** (57): Low 59 % of uses (23 % boosts, median -10.8 dB at 163.35 Hz); Low Mid 56 % of uses (25 % boosts, median -1.6 dB at 426.9 Hz); High Mid 50 % of uses (48 % boosts, median -0.8 dB at 1970 Hz); High 43 % of uses (92 % boosts, median +3.2 dB at 2610 Hz)
- **keys group · Filter** (56): Mode LP; Cutoff 244.7 Hz; Resonance 49 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 7 %
- **bass group · Maximizer** (55): Amount 23 %; Curve 38.6 %; Turbo Off
- **synth group · Lofi** (50): SR 20 kHz; Bits 10; Smooth 100 %; Stereo 100 %; Mix 20 %
- **vocal group · Limiter** (49): Mode Transparent; Threshold -2.2 dB; Release 1 ms; Ceiling -0.3 dB
- **vocal group · EQ** (46): Low 56 % of uses (23 % boosts, median -4.2 dB at 178.45 Hz); Low Mid 69 % of uses (12 % boosts, median -2.4 dB at 511 Hz); High Mid 56 % of uses (73 % boosts, median +2 dB at 1970 Hz); High 63 % of uses (93 % boosts, median +2.8 dB at 2610 Hz)
- **fx group · EQ** (45): Low 55 % of uses (24 % boosts, median -6.4 dB at 136.2 Hz); Low Mid 53 % of uses (8 % boosts, median -2 dB at 439.7 Hz); High Mid 55 % of uses (72 % boosts, median +1.2 dB at 2357.8 Hz); High 53 % of uses (83 % boosts, median +2.2 dB at 2610 Hz)
- **drums group · Freq Shifter** (41): Coarse 27 %; Fine 0 %; Feedback 75 %; Stereo 75 %; Invert On; Mix 0 %
- **other group · Filter** (40): Mode LP; Cutoff 291.3 Hz; Resonance 22.5 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Decay 39 %
- **drums group · Chorus** (40): Rate 50 %; Amount 50 %; Mix 0 %
- **keys group · Perform FX** (39): Mode Filter; Engage Off; Frequency 217.5 Hz; Type LP; Resonance 40 %; Min. Freq 14.6 Hz; Max. Freq 26.6 kHz; Saturation 15 dB
- **drums group · Distortion** (39): Mode Analog; Saturation 25 %; Bass 100 %; Tone 100 %; Focus Off; Definition 50 %; Mix 0 %; Drive 16.95 %
- **other group · Perform FX** (39): Mode Filter; Engage Off; Frequency 26.6 kHz; Type LP; Resonance 40 %; Min. Freq 14.6 Hz; Max. Freq 26.6 kHz; Saturation 15 dB
- **other group · Maximizer** (38): Amount 27.5 %; Curve 27 %; Turbo Off
- **bass group · Filter** (36): Mode HP; Cutoff 75.8 Hz; Resonance 14 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **other group · Compressor** (36): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.06 ms; Release 100 ms; Gain -3 dB
- **fx group · Compressor** (36): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **drums group · FM** (35): Rate 58 %; Split 75 %; Contour 75 %; Amount 0 %
- **fx group · Maximizer** (30): Amount 30 %; Curve 31 %; Turbo Off
- **guitar group · Limiter** (29): Mode Transparent; Threshold 0 dB; Release 1 ms; Ceiling -0.3 dB
- **bass group · Lofi** (29): SR 20 kHz; Bits 10; Smooth 100 %; Stereo 100 %; Mix 0 %
- **synth group · Beat Delay** (28): Time 3 /16; Offset 0; Feedback 50 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 0 %; Mix 8.5 %
- **fx group · Perform FX** (27): Mode Filter; Engage Off; Position 233.1 ms; Delay Time 0 %; Feedback 79.2 %; Freq Shift -100 Hz; Wet Level 20 %; Frequency 132.5 Hz
- **drums group · Gate** (27): Threshold -5.8 dB; Attack 0 %; Hold 50 %; Release 25 %; Mix 0.6 %
- **synth group · Reverb** (27): Mode Room; Reverb Time 1.25 s; Room Size 20.5 %; Damping 50 %; Modulation 29.5 %; Diffusion 80 %; Pre Delay 0 ms; Mix 17 %
- **drums group · Cabinet** (26): Cabinet A 2x12; Microphone Dy 57; Distance 38 %; Mix 0 %
- **drums group · Reflex** (26): Color 63.5 %; Smooth 68.5 %; Size 25 %; Mix 0 %
- **guitar group · EQ** (25): Low 72 % of uses (38 % boosts, median -4.2 dB at 104.1 Hz); Low Mid 44 % of uses (18 % boosts, median -3.2 dB at 630 Hz); High Mid 68 % of uses (52 % boosts, median +0.8 dB at 1970 Hz); High 72 % of uses (88 % boosts, median +2.8 dB at 2610 Hz)
- **synth group · Grain Stretch** (25): On Off; Stretch 100 %; Loop 32; Pitch 100 %; Link Off; Size 25 %; Mix 100 %
- **bass group · Saturator** (25): Mode Classic; Input 19 %; Contour 75 %; Drive 14 %; Charge 54.5 %; Overload Off; Bypass Off; Bass 80 %
- **keys group · Maximizer** (24): Amount 21.5 %; Curve 32.5 %; Turbo Off
- **brass group · Limiter** (23): Mode Transparent; Threshold -5.2 dB; Release 1 ms; Ceiling -0.3 dB
- **synth group · Metaverb** (23): Size 50 %; Low 50 %; High 50 %; Pan C; Mix 29 %
- **fx group · Beat Delay** (22): Time 3 /16; Offset 0; Feedback 65 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 37 %; Mix 22.5 %
- **vocal group · Filter** (21): Mode LP; Cutoff 12.5 kHz; Resonance 50 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **keys group · Reverb** (21): Mode Room; Reverb Time 1.9 s; Room Size 20 %; Damping 50 %; Modulation 40 %; Diffusion 80 %; Pre Delay 0 ms; Mix 14 %
- **keys group · Lofi** (20): SR 17.7 kHz; Bits 10; Smooth 100 %; Stereo 100 %; Mix 0 %
- **other group · Reverb** (19): Mode Room; Reverb Time 1.4 s; Room Size 20 %; Damping 50 %; Modulation 20 %; Softness 90 %; Pre Delay 0 ms; Mix 23 %
- **vocal group · Perform FX** (19): Mode Stutter; Engage Off; Frequency 224.75 Hz; Time 1 /8.; Feedback 79.2 %; Pump 0 %; Wet Level 70.5 %; Mix Mode Mix
- **vocal group · Beat Delay** (18): Time 3 /16; Offset 0; Feedback 54.3 %; Crossover 25 %; Color 50 %; Split 25 %; Stereo 20 %; Mix 19 %
- **other group · Beat Delay** (18): Time 3 /16; Offset 0; Feedback 50 %; Crossover 25 %; Color 60 %; Split 35 %; Stereo 32 %; Mix 13.5 %
- **vocal group · Compressor** (17): Mode Classic; Threshold -10.3 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **synth group · Flanger** (17): Frequency 50 %; Feedback 50 %; Invert Off; Amount 75 %; Source LFO; Speed 1 Hz; Stereo 50 %; Mix 0 %
- **keys group · Metaverb** (17): Size 58 %; Low 50 %; High 50 %; Pan C; Mix 12 %
- **vocal group · Maximizer** (16): Amount 25 %; Curve 48.5 %; Turbo Off
- **fx group · Filter** (16): Mode LP; Cutoff 12.5 kHz; Resonance 36.5 %; Amount 0 %; Source LFO; Speed 1.14 Hz; LFO Shape 50 %; Phase 0 %
- **synth group · Saturator** (16): Mode Tape; Input 3 dB; Contour 19.1 k; Drive 1.1 dB
- **synth group · Transient Master** (16): Input Gain 0 dB; Attack 10 %; Sustain 0 %; Limit On
- **synth group · Grain Delay** (16): Pitch 0; Size 25 %; Jitter 0 %; Reverse Off; Space 7.6 %; Density 25 %; Mod 0 %; Mix 0 %
- **vocal group · Reverb** (15): Mode Room; Reverb Time 1.75 s; Room Size 23.5 %; Damping 50 %; Modulation 20 %; Diffusion 80 %; Pre Delay 0 ms; Mix 23 %
- **brass group · EQ** (15): Low 53 % of uses (25 % boosts, median -2.4 dB at 86.9 Hz); Low Mid 46 % of uses (14 % boosts, median -2 dB at 439.7 Hz); High Mid 46 % of uses (85 % boosts, median +2 dB at 1970 Hz); High 40 % of uses (100 % boosts, median +3.2 dB at 2610 Hz)
- **send fx group · Compressor** (15): Mode Classic; Threshold -10 dB; Knee 50 %; Amount 75 %; Attack 0.25 ms; Release 100 ms; Gain -3 dB
- **synth group · Ice** (15): Color 75 %; Ice 33 %; Size 10 %; Mix 0 %

## Tuning of the sounds

Expansion sounds are not all at concert pitch. Some drift on purpose (sampled analog synths), some run through a
resonator or a pitch effect, and some samples sit off their root key. Each is fine alone; two together beat against
each other, and a part sounds out of tune with every note right. Measure each melodic sound before writing parts
(SKILL.md, "Checking sounds and levels by measuring"), fix an offset with the Sampler's Tune (semitones, two decimals),
and replace a sound whose pitch moves by more than about +-15 cents within a note in a part that plays against chords.

## A bed under speech

Music under a voice (a video, a podcast) has to leave the voice's range and attention free. What worked, measured on
a 3-minute track made on the device:

- **One melodic layer at a time** over a pad. A second arpeggio or a lead turns the bed into a song.
- **Plain triads**, changing every two bars. Added 9ths, 7ths and suspensions stack seconds that rub against each
  other, against the delay and reverb tails, and against the voice.
- **Arpeggios on chord tones**: root, fifth, octave, fifth, the same figure every beat; a cycle that doesn't divide
  the bar (5 steps against 16ths) reads as a melody.
- **Bass on the roots**: a note a bar, or 8ths for drive. A half-time snare (beat 3) leaves the voice room.
- **Short tails**: Beat Delay feedback at 25 % and mix 10-15 % on the arpeggio, reverb Modulation about 10 % (it
  detunes held notes).
- **Levels**, as the RMS of each group's busiest pattern rendered at group level (after its fader): drums and bass about
  -22 dBFS, pad and arpeggio about -27, glitches and effects about -40. With a transparent Limiter on the master the
  whole sits around -17 dBFS.

## Module parameters that behave unexpectedly

- **Reverb, Low Shelf and High Cut** (the EQ page) run against their values: value 0 is 0 dB and 20 kHz, value 1 is
  -12 dB and 2 kHz, linear between (-3 dB is 0.25, 8 kHz is 0.667). `min_display` and `max_display` show it.
- **Beat Delay, Stereo** is bipolar: value 0.5 is 0 %, 0 is -100 %, 1 is +100 %.
- **Sampler, the Pitch destinations** of the Modulation Envelope and LFO pages bend every note; look there when a
  sound measures unsteady (an LFO on Pitch, its depth on the mod wheel, is a common case).
