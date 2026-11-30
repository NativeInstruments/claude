<!-- Condensed from the NKS SDK documentation (Kontakt): Configuring Automation; NKS Parameter Descriptive Info and NKS navigation via KSP; Supporting the KOMPLETE KONTROL S-Series Keyboard Light Guide; Available Light Guide Colors -->

# NKS: automation, parameter info, navigation, Light Guide

Guidelines for instruments that integrate with Komplete Kontrol and Maschine (NKS). Products submitted to NI must follow them.

## Automation

NKS assigns parameters through host automation.
- Make automatable: controls a hardware controller should reach and that work in real time.
- Keep non-automatable: controls that change the GUI (tabs, page buttons) and controls that load or purge samples.
- Handle with care: controls that load IRs, controls with several functions (e.g. a knob acting on the selected mixer channel), and automatable controls that drive other automatable controls ("morph" sliders).
- Every automatable widget needs `$CONTROL_PAR_AUTOMATION_NAME`: Title Case ("Cutoff", not "CUTOFF"), ideally ≤ 8 characters but readable, standard abbreviations.
- Without NKS2 navigation, pages follow automation IDs: 0–7 on the first page, 8–15 on the second, and so on. With navigation (below), keep the ID order logical anyway, since hosts list parameters by ID.
- Value strings: set `$CONTROL_PAR_LABEL` (see `ui.md`) for every automatable widget, or hosts show a raw number or nothing. Update it in `on init`/`on persistence_changed`, in the widget's `on ui_control`, and wherever else the value changes (preset system, keyswitches, other controls). At most 8 characters, a space between number and unit (`"12 dB"`). Generic controls run 0 % to 100 % (unipolar) or −100 % to 100 % (bipolar). Switches send "On"/"Off" by default; set a label when they mean something else.

## NKS2 parameter info and navigation [7.6+]

NKS2 parameter descriptions and page navigation are set from KSP. All commands work in any callback; the result is saved with the NKI. Parameter info is set per widget; navigation refers to parameters by their automation ID (`$CONTROL_PAR_AUTOMATION_ID`, see `ui.md`).

### Parameter info

Set per widget with `set_control_par(<ui-id>, <par>, <value>)` unless noted.

- `$CONTROL_PAR_SHORT_NAME` (string, `set_control_par_str`) — short name for NKS. Without it the name comes from `$CONTROL_PAR_AUTOMATION_NAME`.
- `$CONTROL_PAR_NKS_TYPE` → `$NI_NKS_TYPE_{CONTINUOUS_UNI,CONTINUOUS_BI,DISCRETE_UNI,DISCRETE_BI,TOGGLE}`
- `$CONTROL_PAR_NKS_STYLE` → `$NI_NKS_STYLE_{KNOB,VALUE,MENU,WAVEFORM,FILTERTYPE,POWER,TEMPOSYNC}`
- `$CONTROL_PAR_NKS_NUM_VALUES` — number of values of a discrete type.
- `$CONTROL_PAR_NKS_STR_VALUES` — display string per value of a discrete type: `set_control_par_str_arr(<ui-id>, $CONTROL_PAR_NKS_STR_VALUES, <string>, <index>)`.
  - With style `WAVEFORM` or `FILTERTYPE`, strings that match an icon name show the icon; any other string is shown as text.
  - Waveform icons: `default, sine, square, square2, square3, square4, triangle, triangle2, triangle3, triangle4, saw, saw2, saw3, saw4, noise, pwm, wavetable, wavetable2, wavetable3, wavetable4, complex`
  - Filter-type icons: `default, hi_pass, resonant_hi_pass, lo_pass, resonant_lo_pass, band_pass, all_pass, bell, prop_q, band_shelf, analog_lo_shelf, analog_hi_shelf, baxandall_lo_shelf, baxandall_hi_shelf, comb, band_reject`

```
on init
    declare ui_knob $Shape (0, 4, 1)
    declare !shape_names[5]
    declare $i
    set_control_par(get_ui_id($Shape), $CONTROL_PAR_AUTOMATION_ID, 0)
    set_control_par_str(get_ui_id($Shape), $CONTROL_PAR_SHORT_NAME, "Shape")
    set_control_par(get_ui_id($Shape), $CONTROL_PAR_NKS_TYPE, $NI_NKS_TYPE_DISCRETE_UNI)
    set_control_par(get_ui_id($Shape), $CONTROL_PAR_NKS_STYLE, $NI_NKS_STYLE_WAVEFORM)
    set_control_par(get_ui_id($Shape), $CONTROL_PAR_NKS_NUM_VALUES, 5)
    !shape_names[0] := "sine"
    !shape_names[1] := "triangle"
    !shape_names[2] := "saw"
    !shape_names[3] := "square"
    !shape_names[4] := "noise"
    $i := 0
    while ($i < 5)
        set_control_par_str_arr(get_ui_id($Shape), $CONTROL_PAR_NKS_STR_VALUES, !shape_names[$i], $i)
        inc($i)
    end while
end on
```

### Navigation

Pages are organised in **groups** (group 0 = the performance group) that can contain named **sections**. Sizes and the number of groups are not fixed.
- The performance group must contain at least one parameter and should hold no more than 16. It cannot be named.
- Additional (edit) groups are optional, hold up to 32 parameters each, and **must be named** to display and work correctly.
- A parameter can appear in several groups. Sections are optional labels, not tied to parameters.

Commands:
- `set_nks_nav_par(<group>, <index>, <automation-id>)` — place the parameter with that automation ID at position `<index>` of `<group>`.
- `get_nks_nav_par(<group>, <index>)` → automation ID at that position, or −1.
- `set_nks_nav_name(<group>, <index>, <name>)` — name a section (`<index>` = section position) or, with `<index>` = −1, the group itself.
- `get_nks_nav_name(<group>, <index>)` → name, or `""` if none.
- `reset_nks_nav()` — clear the whole navigation. Call it in `on init` before building the navigation, and before rebuilding it at runtime so parameters from the previous layout don't stay. Avoid it in fast callbacks (`on note`, `on controller`).

```
on init
    reset_nks_nav()
    { performance group: section label at position 0, parameters with automation IDs 0 and 1 }
    set_nks_nav_name(0, 0, "Filter")
    set_nks_nav_par(0, 0, 0)
    set_nks_nav_par(0, 1, 1)
    { edit group 1 named "Source", section label at position 0, parameter with automation ID 2 }
    set_nks_nav_name(1, -1, "Source")
    set_nks_nav_name(1, 0, "Osc")
    set_nks_nav_par(1, 0, 2)
end on
```

Because navigation is built from KSP, layouts can change at runtime (e.g. per sound source) without breaking existing automation, unlike NKS1 pages.

## Light Guide and key names

Keyboard commands (`events.md` → Keyboard) drive Kontakt's on-screen keyboard and the Komplete Kontrol S-Series Light Guide.
- Key types: `$NI_KEY_TYPE_DEFAULT` for keys that sound, `$NI_KEY_TYPE_CONTROL` for keyswitches and other function keys (Komplete Kontrol's Scale and Arp then leave them alone), `$NI_KEY_TYPE_NONE` to reset a key. Reset all 128 keys in `on init` before setting the used ones.
- Colors: `$KEY_COLOR_INACTIVE` for keys without a function. `$KEY_COLOR_WHITE`/`$KEY_COLOR_BLACK` are deprecated. Other schemes than the one below are rejected.
  - Melodic: `$KEY_COLOR_RED` for keyswitches, pattern selection and similar. `$KEY_COLOR_DEFAULT` for mapped keys when red is the only other color. To tell several instruments apart use the main colors `RED`, `LIGHT_ORANGE`, `YELLOW`, `GREEN`, `CYAN`, `BLUE`, `VIOLET`, `MAGENTA`, with neighbouring colors for similar instruments.
  - Drum kits and percussion: kick `$KEY_COLOR_RED`, toms/percussion `ORANGE`, snare `WARM_YELLOW`, hi-hat `CYAN`, claps `FUCHSIA`, other `BLUE`.
- Trigger states (`set_key_pressed`, needs `set_key_pressed_support(1)`): show script-generated notes that actually sound (e.g. a sequencer), not notes used for internal communication. Latch the active keyswitch: it stays lit until another one is selected.
- Key and range names: shown on the keyboard display and in Kontakt's Info Pane (hover the on-screen keyboard to check). Key names apply to keys of type CONTROL, ≤ 25 characters; range names ≤ 15. Title Case. Leave them out for generic instruments such as a piano. `set_key_name(<note>, "")` clears a name.
