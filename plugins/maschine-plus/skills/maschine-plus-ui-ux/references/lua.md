# Lua in the hardware scripts

What the Lua of the hardware scripts offers, checked on a Maschine+ with system update 2.4.0 and Maschine 3.7.3 by a
script in the Custom overlay that reported its environment.

## The language

Lua 5.4, not LuaJIT, with 64-bit integers. The Lua 5.1 names are gone: there is no `loadstring`, `unpack` (use
`table.unpack`), `setfenv`, `getfenv` or `module`, and no `bit32` (use the operators `&`, `|`, `~`, `<<`, `>>`).

## The standard libraries

All of them are open:

| Library | Functions |
|---|---|
| `string` | `byte` `char` `dump` `find` `format` `gmatch` `gsub` `len` `lower` `match` `pack` `packsize` `rep` `reverse` `sub` `unpack` `upper`, and NI's `split` |
| `table` | `concat` `insert` `move` `pack` `remove` `sort` `unpack`, and NI's `contains` `copy` `findKey` |
| `math` | the standard functions and constants, and NI's `bound` `inRange` `normalizeValue` `round` `sgn` `toggle` `wrap` `xor` |
| `io` | `close` `flush` `input` `lines` `open` `output` `popen` `read` `stderr` `stdin` `stdout` `tmpfile` `type` `write` |
| `os` | `clock` `date` `difftime` `execute` `exit` `getenv` `remove` `rename` `setlocale` `time` `tmpname` |
| `debug` | the standard functions, and NI's `printCallStack` |
| `coroutine`, `utf8`, `package` | the standard functions |

NI's functions are defined in `Scripts/Shared/Helpers/MiscHelper.lua` of the export: read them there before relying
on one. The base functions are the standard ones of Lua 5.4: `assert`, `collectgarbage`, `dofile`, `error`,
`getmetatable`, `ipairs`, `load`, `loadfile`, `next`, `pairs`, `pcall`, `print`, `rawequal`, `rawget`, `rawlen`,
`rawset`, `require`, `select`, `setmetatable`, `tonumber`, `tostring`, `type`, `warn`, `xpcall`. `os.exit` ends
Maschine itself: never call it.

## Globals

- Reading a global that does not exist raises `Trying to use undefined global variable X`; assigning a new global
  works. Make your names `local`, or fields of your class.
- Besides the libraries and about 220 classes and helpers of the built-in scripts (`PageMaschine`, `LEDHelper`, ...),
  Maschine provides:
  - `NI`, the API tables: `NI.HW`, `NI.DATA`, `NI.GUI`, `NI.UTILS`, `NI.DB3`, `NI.APP`, `NI.ACCESSIBILITY`,
    `NI.NSA`, `NI.HOSTING`;
  - `App`, `NHLController` and `GlobalResourceLoader`, the objects for the application, the controller and the
    resources;
  - the numbers `CONST_INVALID_NOTE`, `NPOS` and `PARAM_*`, and the strings `NameText`, `UnitText`, `ValueText`.

## print

`print` writes to Maschine's log, at the trace level:

```bash
ssh root@maschine-plus.local 'journalctl -u maschine --since "-2min" | grep "trace\]"'
```

The journal command of the loop in SKILL.md leaves trace lines out (`grep -v "trace\]"`), and with them `print`.

## require

`require "Scripts/Shared/Helpers/MiscHelper"` names a file by its path below the scripts' folder, without `.lua`.
With the overlay on, `package.path` is the card's `Custom/<version>/?.lua`: a file of yours at the path of a built-in
script replaces it, and a new file of yours is found the same way. The built-in scripts are compiled into Maschine
and are used where the card has no file at that path.

## Files and commands

- The scripts run inside Maschine as the user `ni-maschine`, whose home is `/home/ni-maschine`. `io.open` reads and
  writes wherever that user may, such as `/tmp`, the SD card and that home folder.
- `os.execute` and `io.popen` run shell commands as that user, so a custom script can do whatever that user can.
  Push only scripts you trust, as you would install only programs you trust.
- A script holds up the controller while it runs: while it waits for a command, reads a large file or runs a long
  loop, the device does not respond. If it waits long enough, the hardware watchdog restarts the device (it
  happened once on the device during these checks). Keep what runs at load time and on each tick short.

## The API

`references/lua-api.md` lists every name a script can reach: the functions and constants of the `NI` tables, the
types (`NI.DATA.Group`, `NI.GUI.Label`, ...) with their methods, and the types of the global objects. It was read
from the Lua state of Maschine 3.7.3 on a Maschine+, and it has names only. For the arguments and what a call
returns, read how the built-in scripts call it. In the export (`scripts/pull.sh`, see SKILL.md):

```bash
cd ~/mplus/Built-in/$V/Scripts
grep -rn 'NI.DATA.<name>' .                                                    # every call of one, with its arguments
grep -rhoE 'NI\.DATA\.[A-Za-z_]+\.[A-Za-z_]+' . | sort | uniq -c | sort -rn   # the model's functions, most used first
grep -rhoE '(App|NHLController|GlobalResourceLoader):[A-Za-z_]+' . | sort | uniq -c | sort -rn
```

Reading the list:

- `App` is a `NI.DATA.Maschine`, `NHLController` a `NI.HW.MH1071`. A type lists only the members it defines
  itself: the controller's methods are those of `NI.HW.MaschineControllerBase` and `NI.HW.ControllerBase`, and
  `getPageStack` of `NI.HW.HardwareDisplay`.
- The export has the scripts of the other controllers too (Jam, Mikro, Komplete Kontrol), and they use names the
  Maschine+ does not have: `NHLController:getStrumming()` and `NI.HW.PAGE_SNAKE` are `nil` on it. A name that is
  not in `lua-api.md` does not exist on the Maschine+.
- It is the list of Maschine 3.7.3. A later Maschine can add and remove names: check a name in that version's
  built-in scripts, or guard it with `if NI.HW.X then`.
- The functions of `NI.UTILS.NativeOSHelpers` act on the system: `reboot`, `poweroff`, `rebootToRecovery`,
  `enableUSBStorageMode`, `setEnhancementEnabled`, `runEnhancementAction` and `unlockEnhancements`, which cannot be
  undone. Call one only when the user asks for exactly that.
- Do not list the API from a script with `pairs` or a loop that indexes Maschine's tables: walking the `NI` tables
  and Maschine's objects that way hung Maschine, and then crashed it (SIGSEGV). `lua-api.md` was made by reading the
  tables raw (`next`, `rawget`, `getmetatable`), which calls nothing of Maschine.
