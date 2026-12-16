---
name: maschine-plus-mcp
description: Make music on a Maschine+ through Maschine's MCP server (port 3019), and choose the Maschine Expansions for it. Covers every Maschine Expansion (genre, styles, mood, what is in it, its shop page with previews) and finds the ones that fit, split into installed, owned but not installed (installs them on request) and available to buy; checks for expansions released since. Carries what the expansions' demo projects measure, by genre and by mood - tempo, keys, drum grids and velocities, kit layout, song forms, sounds per role, effect chains and settings, bass and chord writing, pattern variation, the tuning of expansion sounds - and how to check sounds and levels by rendering and measuring. Use whenever a task means producing or editing music on the device through MCP, or picking sounds for a style - "make a house beat on the maschine-plus", "which expansion fits dark lo-fi", "what do I own for afrobeats", "are there new expansions", "build a boom bap track". Customizing the device's UI is maschine-plus-ui-ux.
license: Apache-2.0
---

# Making music on the Maschine+ through MCP

Two jobs: choosing the expansions whose sounds fit what the user wants to make, and making the music with Maschine's
MCP tools, guided by what NI's own demo projects do in that genre and mood.

## The references

| File | Read it for |
|---|---|
| `references/catalog.md` | every Maschine Expansion (114): genres, styles, moods, atmosphere, what is in it, what it is best for, demo tempos and keys, the shop page (audio previews) |
| `references/moods.md` | per mood and per style: which expansions carry it, and what their demos measure (tempo, how often minor, which group roles) |
| `references/genres/<genre>.md` | everything for writing in one genre: its styles and expansions, tempo, keys, drum grids and feel, arrangement, patterns and variation, sounds per role, effect chains and settings, melodic writing |
| `references/production.md` | what holds across all genres: group layouts, the kit pad layout, pattern and section lengths, the master chain, typical effect settings per role |
| `scripts/mcp.py` | the MCP client: `tools [filter]`, `schema <tool>`, `call <tool> '<json>'`, `screenshot <file.png>` |
| `scripts/expansions.py` | `find` the expansions for a sound, sorted by what the user has; `new` for expansions released since the catalog; `show <title>` |
| `scripts/measure_wav.py` | a rendered WAV measured instead of heard: pitch against the note played, loudness, decay, brightness (see "Checking sounds and levels by measuring") |

Genre files: `hip-hop-rnb`, `techno-house`, `electronica-experimental`, `future-bass`, `funk-soul`, `edm`, `indie-pop`,
`other` (genre-spanning collections). They are NI's genre families; an expansion filed under two is counted in both.

The figures are measured over the demo projects of the 106 expansions analyzed on a Maschine+ (December 2026), so they
describe NI's demos, not each expansion's content as a whole: a sound or effect no demo uses does not appear. Moods,
styles and atmosphere come from the shop descriptions. Eight expansions have no measured data: Prismatic Bliss (no
Maschine+ version) and seven that were not available for the analysis; the catalog says which.

**What the device needs.** Maschine+ system update 2.4.0 or later, unlocked, with MCP Server switched ON on
Settings > SYSTEM > ADVANCED. The server is at `http://maschine-plus.local:3019/mcp`; the ADVANCED page shows the
address without `/mcp`, so add it when you set up an MCP client. It has no authentication: anyone on
the network can use it, so switch it on only on a network you trust, and off when you are done. `MASCHINE_MCP`
overrides the address for `mcp.py` and `expansions.py`. `scripts/mcp.py tools [filter]` lists the tools, `mcp.py schema <tool>` shows a
tool's arguments, `mcp.py call <tool> '<json>'` calls one. An empty reply or a refused connection means MCP Server is off: only the user can switch it on.

## Choosing expansions for what the user wants

1. **Translate the request** into styles, moods and a genre family. The vocabularies are the headings and the style
   table of `references/moods.md` (moods: dark, moody, melancholic, warm, nostalgic, dreamy, chill, uplifting, euphoric,
   energetic, aggressive, gritty, raw, lush, hypnotic, playful, sensual, spiritual, futuristic, retro,
   groovy, epic, eerie, organic). "Late-night rainy lo-fi" is style lo-fi hip hop, moods chill, melancholic, nostalgic.
   Keep free words that name instruments or eras ("rhodes", "808", "90s").
2. **Rank and check ownership:** `scripts/expansions.py find --style "lo-fi hip hop" --mood chill --mood melancholic
   rhodes`. It asks the device (`list_products`) and prints three groups:
   - **installed**: usable now;
   - **owned, not installed**: in the user's account, with the size; installing takes minutes per GB;
   - **not owned**: with the shop page, which has audio previews. (Prismatic Bliss shows as not available for the
     Maschine+.)

   If the store list is not ready (not logged in, no internet) only the installed products are known, and the script
   says so. `--offline` ranks without the device.
3. **Answer** with a short recommendation per group: why each fits (its atmosphere and "best for" lines in
   `references/catalog.md`), the closest installed choice first. Offer to install an owned one; never install without
   the user's yes. Mention shop items as options with their link, without pushing a purchase.
4. **Install on request:** `install_product` with the upid, follow it with `get_product_tasks` until done. The browser
   lists the product about 15 s after it is installed, without a restart. A plug-in update needs a restart: the task
   reports `restart_required`.

### Checking for new expansions

- `scripts/expansions.py new` lists the products in the user's account that are neither in the catalog nor known
  non-expansion products (Play Series instruments, Kontakt and Reaktor libraries, ...). Each one is a candidate: look
  it up on its shop page (`https://www.native-instruments.com/products/<title-in-kebab-case>`) to see whether it is an
  expansion, and describe it from that page.
- New releases the user does not own appear only on the shop: the collection
  `https://www.native-instruments.com/collections/maschine-expansions` (it may need a browser; the site turns away
  some scripted requests). Compare its titles with `references/catalog.md`.
- A new expansion has no measured data here: use its shop description for genre and mood, and its demo projects on
  the device (below) for the production details.

## Units and conventions

| | |
|---|---|
| Time | ticks, **960 per quarter note**; a 4/4 bar is 3840, a 16th 240. All expansion projects are 4/4 |
| Indices | groups, sounds (pads), patterns, scenes, sections are 0-based. Sound 0 is pad 1, bottom left |
| Drums | each pad is its own sound; drum notes go to the sound at **pitch 60** (C3), one note per hit |
| Melodic | notes at their pitch on one sound (Sampler multisample, Massive, Bass Synth, ...) |
| Focus | the sound and note tools work on the **focused group and pattern**: `focus_group` / `create_pattern` / `edit_pattern` first |
| Undo | most changes are one undo step each; nothing is saved until `save_project` |
| Library | expansion = browser **product** with the expansion's title; content under `/run/media/mmcblk0p1/Native Instruments/<Title>/` (Projects, Groups, Sounds, Samples) |

## The tools by task

- **Project:** `get_project`, `new_project`, `load_project`, `save_project`, `save_project_with_samples`, `set_tempo`,
  `get_transport` / `start_transport` / `stop_transport` / `restart_transport`, `set_loop`.
- **Library:** `list_browser_products`, `set_browser` (tab, file_type: Project, Group, Sound, Instrument, Effect, Loop,
  One-shot; search_text, product, bank, subbank), `get_browser`, `select_browser_item` (prehear), `load_browser_item`,
  `load_file` / `load_into_sound` / `import_group` by path, `set_prehear`, `get_browser_item_previews`.
- **Groups and sounds:** `list_groups`, `create_group`, `focus_group`, `set_group_name` / `set_group_color`,
  `copy_groups` / `cut_groups` / `paste_groups`, `delete_group`, `list_sounds`, `focus_sound`, `set_sound_properties`,
  `save_group`, `save_sound`.
- **Notes:** `create_pattern`, `list_patterns`, `edit_pattern`, `set_pattern` (`name`, `color`, `length_ticks`), `add_notes` (with
  `replace`), `get_notes`, `get_events`, `delete_events`, `set_events` (probability, muted), `add_midi_events`,
  `add_modulation` / `get_modulation` / `clear_modulation`, `get_note_settings` / `set_note_settings`,
  `get_scale_engine` / `set_scale_engine`, `set_event_recording`, `export_midi`, `export_audio`.
- **Arrangement:** `list_scenes`, `create_scene`, `set_scene` (which pattern of a group plays), `edit_scene`,
  `list_sections`, `create_section`, `set_section`, `edit_section`, `get_arranger` / `set_arranger` (Idea Space or
  Timeline, song layer), clips (`list_clips`, `create_clip`, `set_clip`, `edit_clip`), `set_playhead_position`.
- **Sound design and mix:** `list_internal_modules`, `list_available_plugins`, `get_chain`, `create_module`,
  `add_plugin`, `move_plugin`, `remove_plugin`, `get_parameters`, `set_parameter` / `set_parameters` (normalized or by
  display value), `get_sampler`, `apply_slicing`, `split_slice`, `set_audio_module`, routing (`get/set_group_routing`,
  `get/set_sound_routing`, `get/set_master_routing`), parameter snapshots (`store_parameter_snapshot`,
  `recall_parameter_snapshot`, `delete_parameter_snapshot`; morphing and the perform grid with
  `get_perform_settings` / `set_perform_settings`).
- **Device and products:** `get_app_info` (product, version, whether it is a beta; see "Setting plug-in parameters"),
  `get_hardware_screenshot`, `get_open_dialog` / `press_dialog_button`, `get_performance` (with `set_performance` and
  `store_performance_data` to record CPU, memory and audio load as CSV), `get_system_settings` / `set_system_settings`
  (sample rate, buffer size, Ableton Link, airplane mode), `list_products` / `install_product` / `uninstall_product` /
  `get_product_tasks`, `rescan_library`, `get_content_paths`.
- **Advanced features (developer tools):** `export_hardware_resources` and `reload_hardware_scripts` (Custom
  Resources: EXPORT and RELOAD), `rescan_custom_vsts` and `list_custom_vsts` (Custom VSTs: RESCAN and LIST), and the
  two switches `set_custom_resources {"enabled": true|false}` and `set_custom_vsts {"enabled": true|false}`.  On a locked device every tool of the advanced
  features fails, and `reload_hardware_scripts` reloads the built-in scripts, not the user's. Details: the skills
  maschine-plus-ui-ux and maschine-plus-vst.

Check a tool's arguments with `mcp.py schema <name>` before the first call. The descriptions state the focus a tool
uses, its undo behavior and what it returns. `get_browser` returns at most 100 results per call (`offset` for the rest), and
`set_browser` refuses while the browser is still searching: call `get_browser` until `busy` is false first.

## Setting plug-in parameters

Call `get_app_info` once per session: `version` names the Maschine that runs (e.g. "3.7.3 (R0)").

The parameters of Maschine's own modules (Sampler, EQ, Compressor, Reverb, Beat Delay, Limiter, ...) take `display`.
A plug-in's parameters show the texts the plug-in formats, and some plug-ins format only the value they have now:
Kontakt instruments, for example, and plug-ins in VST2 format. Check a plug-in parameter in `get_parameters` before
setting it:

- **The check:** `min_display` and `max_display` are missing, or equal to each other, or every entry of `choices` is
  the same. Then the plug-in reports only its current value. Skip empty slots: parameters named "-", "#000",
  "#001", ... or nothing, or showing "n/a".
- **Set such a parameter by `value` (0-1), never by `display`.** A display text is refused ("The parameter goes from
  "-8.3 dB" to "-8.3 dB""), and the text it already shows is accepted but moves the parameter elsewhere (a Kontakt
  instrument's Noise went from -5.8 dB to -inf dB).
- **Read the result with `get_parameters`.** On Maschine 3.7.3 the reply of `set_parameter` still shows the text from
  before the call.
- **To reach a target**, take two points whose texts you know (the current value and one more set), interpolate
  the value for the target, set it and read it back; repeat with the nearest points. A one-decimal target usually
  takes 2-4 sets; where the scale is uneven, halve the interval instead. The two points also show whether the
  parameter runs against its value. Texts can carry leading spaces ("  2.0 Hz"): compare the numbers, not the
  strings.
- **Switches and steps:** an On/Off without `steps` takes 0 and 1; a parameter with `steps` n has step k at k/n.

Where `get_parameters` shows a real range, `display` works for a plug-in as for Maschine's modules.

## Starting a track

1. **Pick the expansion and tempo** as in "Choosing expansions". Open the genre file of its family
   (`references/genres/<genre>.md`) for tempo, keys and the drum feel; for a mood across genres, `references/moods.md`
   gives its tempo and how often its demos are in minor.
2. `new_project` (ask before discarding changes), `set_tempo` to the genre's median unless the user says otherwise.
3. **Drums:** `set_browser` `{tab: factory, file_type: Group, product: <expansion>}`, `get_browser` for the kits,
   `load_browser_item`. Kits follow one layout (`references/production.md`): pad 1 kick, 2 snare, 3 closed hat,
   4 open hat, 5 second kick, 6 second snare or clap, 7-8 shaker/perc/hats, 13 cymbal; 9-16 percussion, one-shot
   melodic hits and effects. Read the pad names with `list_sounds` rather than assuming.
4. **Pattern:** `create_pattern`, `set_pattern` `length_ticks` (4 bars, 15360 ticks, is the most common, then 8, 2, 1), then `add_notes` per
   sound from the genre file's step grid: kick on the steps marked █ or ▓, snare or clap on 5 and 13, hats on the off-beat
   8ths (house, techno, EDM: steps 3, 7, 11, 15) or on every 8th with ghost velocities (hip hop, funk). Use the genre's
   velocity range rather than a flat 127, and vary the last bar of a 4-bar pattern (fills: pads named Fill / Roll).
   Hip hop, funk and future bass place more snares and hats off the 16th grid than house and techno do. The "Off grid"
   column of the genre file gives the share per role.
5. **Bass and harmony:** a group per part (`create_group`), load a Sound or Instrument from the expansion (Sound file
   type, banks such as Bass, Keys, Synth; the genre file's "Sounds" names the ones the demos use), notes in the genre's
   key. Expansion groups are named by role: Drums, Bass, Synth / Chords / Keys / Lead / Pad, Vox, SFX, Perc, and often
   a Send FX group. Bass lines are mono, short (about a 16th) and around Eb2–D3 (Maschine note names, 60 = C3) in the
   demos; keys and synths carry the chords, mostly minor and major triads and 7ths (the genre file's "Melodic writing").
   **Measure the tuning of every melodic sound before combining them** ("Checking sounds and levels by measuring"):
   many expansion sounds are detuned on purpose, some by more than a semitone (`references/production.md`, "Tuning of
   the sounds"), and two of them together sound out of tune even when every note is right.
6. **Arrange:** one pattern per part per group (the genre file's "Patterns and variation": drums have about 4, melodic
   groups about 3), scenes named by part with `set_scene` choosing each group's pattern, then sections on the timeline.
   The common forms and which roles play in each part are in the genre file's "Arrangement": for example the intro
   mostly drops bass, the hook brings in keys and synths. **Set every group of every scene with `set_scene` once the
   patterns are written**: focusing a pattern (`create_pattern`, `edit_pattern` focus, which the note tools need) puts
   it into the focused scene, as picking a pattern does on the device, so building or rendering parts rearranges the
   scene that happens to be focused. A group left out of `patterns` is removed from that scene.
7. **Mix:** effects per sound role and their typical settings are in the genre file's "Effects" and, across genres,
   `references/production.md` (kick: EQ low boost around 90 Hz, Transient Master, Compressor; hats and keys: low cut,
   high lift; synths and melodic sounds: Beat Delay 3/16 at about 25 % mix). The master gets a Limiter (Transparent,
   threshold 0 dB, ceiling -0.3 dB), sometimes a Maximizer, EQ or Compressor before it. Faders are positions 0..1
   (0.75 is 0 dB, 0.5 about -11.5 dB): set one by reading `level_display` back, and balance the groups by measuring
   their renders. For music under a voice (a video, a podcast), see "A bed under speech" in `references/production.md`.
8. `save_project` to the card (`/run/media/mmcblk0p1/Native Instruments/Maschine 3/Projects/<name>.mxprj`) when the user
   wants to keep it; `get_hardware_screenshot` to show what the device shows.

To learn a style from the source, load one of its expansion's demo projects (`set_browser` file_type Project, or
`load_project` with the path under `<Title>/Projects/`) and read it with `list_groups`, `list_patterns`, `get_notes`,
`list_scenes` and `get_chain`.

## Checking sounds and levels by measuring

An agent can't listen, but it can render on the device and measure the file. That is how to check that a sound is in
tune, compare candidate sounds (decay, brightness) and balance the groups.

1. **Render.** Put the sound on a free pad of a group (a spare group keeps the project's own patterns untouched),
   `create_pattern` in a free cell, `add_notes` one note (around A2-A3, note 57, for pitch; a beat for a pluck, a bar for
   a pad), then `export_audio {"directory": <dir>, "group_index": g, "level": "sound", "sound_index": s}`. At sound
   level it renders the sound through its own chain; at group level the group's focused pattern through the group's
   effects and fader, the tail included, so a group render shows the level the group plays at. The folder must exist:
   `ssh root@maschine-plus.local 'mkdir -p "<dir>"'`.
2. **Copy** the files with tar, which copes with the spaces in the names where `scp` with a glob does not:
   `ssh root@maschine-plus.local 'cd "<dir>" && tar cf - *.wav' | tar xf - -C <local folder>`.
3. **Measure:** `scripts/measure_wav.py --note 57 <files>` prints the pitch's median and spread in cents from the note,
   RMS and peak, how far the note has decayed after 0.5 and 1 s, and a brightness figure; `--span <s>` limits the
   loudness to the first seconds. A sound in tune and steady reads within about +-10 cents; fix an offset with the
   Sampler's Tune (in semitones: -1.30 for +130 cents) and read again.
4. **Clean up:** `edit_pattern {"action": "delete"}` the temporary pattern, delete the spare group, remove the folder,
   and set the scenes again (step 6 of "Starting a track").

## Known limits

- **`export_audio` renders one pattern** of a group or a sound; no tool renders the arrangement. To get the song as a
  file the user exports it on the device.
- **Installing** right after Maschine starts can fail with "The product lists are still being fetched from NI": try
  again after a minute. A download that fails with "name resolution failed" or "a timeout occurred" lost the network:
  start `install_product` again. The last stage ("installing", 100 %) unpacks onto the card and can take minutes.
- **Plug-in parameters that report only their current value** (Kontakt instruments, VST2 plug-ins) cannot be set
  by display text on Maschine 3.7.3: set them by value, see "Setting plug-in parameters".

- Not captured by the analysis: swing (a group / sound property; note positions are stored straight), mixer levels,
  pan and AUX sends, modulation, parameter snapshots, and which preset file a sound or plug-in was loaded from (sound
  names usually match the expansion's sound files). Plug-in parameters are the pages Maschine shows (8 per page), not
  the whole patch.
- The key per project is estimated from the melodic notes and is a hint, not a label from NI.
- Moods and styles are judgments from the shop descriptions, not measurements; check with the previews or by
  prehearing (`select_browser_item`) before committing to a sound.
- Massive and Reaktor presets in an expansion need those plug-ins on the device; `get_location_issues` after loading
  a project shows missing samples or plug-ins.

## License and trademarks

This skill is under the Apache License 2.0. Product names in it are trademarks of their owners: the page
"Licenses and trademarks" of Maschine Plus Lab lists them.
