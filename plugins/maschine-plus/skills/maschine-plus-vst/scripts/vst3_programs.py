#!/usr/bin/env python3
"""Runs ON the device (python3, no extra modules). Loads a VST3 bundle and prints the preset sources a host can read
without the plug-in's window: its program lists (IUnitInfo) and its program-change parameters.

  python3 vst3_programs.py "/run/media/mmcblk0p1/Native Instruments/VST/Dexed.vst3" [--names]

Run it as the user Maschine runs plug-ins as, so the plug-in finds its data and what it writes stays theirs; one
process per plug-in, because a plug-in may crash its host. From the Mac:
  scp vst3_programs.py root@maschine-plus.local:/home/root/
  ssh root@maschine-plus.local 'su -s /bin/sh ni-maschine -c "python3 /home/root/vst3_programs.py <bundle>"'

It passes a minimal host context (IHostApplication: a name, no createInstance) and connects component and controller
(IConnectionPoint), as hosts do; JUCE plug-ins have no parameters before that.
"""
import ctypes, os, sys, uuid

C = ctypes
HRESULT = C.c_int32
IID_ICOMPONENT = uuid.UUID("E831FF31-F2D5-4301-928E-BBEE25697802").bytes
IID_IEDITCONTROLLER = uuid.UUID("DCD7BBE3-7742-448D-A874-AACC979C759E").bytes
IID_IUNITINFO = uuid.UUID("3D4BD6B5-913A-4FD2-A886-E768A5EB92C1").bytes
IID_ICONNECTIONPOINT = uuid.UUID("70A4156F-6E6E-4026-9891-48BFAA60D8D1").bytes
IID_FUNKNOWN = uuid.UUID("00000000-0000-0000-C000-000000000046").bytes
IID_IHOSTAPPLICATION = uuid.UUID("58E595CC-DB2D-4969-8B6A-AF8C36A664E5").bytes
K_RESULT_OK, K_NO_INTERFACE, K_NOT_IMPLEMENTED = 0, -1, -2  # Linux values (tresult)
K_IS_PROGRAM_CHANGE = 1 << 15
String128 = C.c_uint16 * 128


class PClassInfo(C.Structure):
    _fields_ = [("cid", C.c_char * 16), ("cardinality", C.c_int32), ("category", C.c_char * 32), ("name", C.c_char * 64)]


class ProgramListInfo(C.Structure):
    _fields_ = [("id", C.c_int32), ("name", String128), ("programCount", C.c_int32)]


class ParameterInfo(C.Structure):
    _fields_ = [("id", C.c_uint32), ("title", String128), ("shortTitle", String128), ("units", String128),
                ("stepCount", C.c_int32), ("defaultNormalizedValue", C.c_double), ("unitId", C.c_int32),
                ("flags", C.c_int32)]


class _Host:
    """IHostApplication, built by hand: a C object whose first field points at a table of ctypes callbacks."""

    def __init__(self):
        proto = lambda *a: C.CFUNCTYPE(*a)
        self._fns = [
            proto(HRESULT, C.c_void_p, C.c_void_p, C.POINTER(C.c_void_p))(self._query),
            proto(C.c_uint32, C.c_void_p)(lambda this: 1),
            proto(C.c_uint32, C.c_void_p)(lambda this: 1),
            proto(HRESULT, C.c_void_p, C.POINTER(String128))(self._name),
            proto(HRESULT, C.c_void_p, C.c_void_p, C.c_void_p, C.POINTER(C.c_void_p))(self._create),
        ]
        self._table = (C.c_void_p * len(self._fns))(*[C.cast(f, C.c_void_p) for f in self._fns])
        self._obj = (C.c_void_p * 1)(C.cast(self._table, C.c_void_p))
        self.pointer = C.cast(self._obj, C.c_void_p)

    def _query(self, this, iid, out):
        if C.string_at(iid, 16) in (IID_FUNKNOWN, IID_IHOSTAPPLICATION):
            out[0] = this
            return K_RESULT_OK
        out[0] = None
        return K_NO_INTERFACE

    def _name(self, this, name):
        for i, ch in enumerate("Maschine probe\0"):
            name.contents[i] = ord(ch)
        return K_RESULT_OK

    def _create(self, this, cid, iid, out):
        out[0] = None
        return K_NOT_IMPLEMENTED


HOST = None


def connect(a, b):
    pa, pb = query(a, IID_ICONNECTIONPOINT), query(b, IID_ICONNECTIONPOINT)
    if pa and pb:
        method(pa, 3, C.c_void_p)(pb)
        method(pb, 3, C.c_void_p)(pa)


def text(s):
    return bytes(s).decode("utf-16-le", "replace").split("\0")[0]


def method(obj, slot, *argtypes, restype=HRESULT):
    vt = C.cast(C.cast(obj, C.POINTER(C.c_void_p))[0], C.POINTER(C.c_void_p))
    fn = C.CFUNCTYPE(restype, C.c_void_p, *argtypes)(vt[slot])
    return lambda *a: fn(obj, *a)


def query(obj, iid):
    out = C.c_void_p()
    ok = method(obj, 0, C.c_char_p, C.POINTER(C.c_void_p))(iid, C.byref(out)) == 0
    return out.value if ok and out.value else None


def create(factory, cid, iid):
    out = C.c_void_p()
    ok = method(factory, 6, C.c_char_p, C.c_char_p, C.POINTER(C.c_void_p))(cid, iid, C.byref(out)) == 0
    return out.value if ok and out.value else None


def probe(factory, cid, name, names):
    component = create(factory, cid, IID_ICOMPONENT)
    if not component:
        print("  cannot create the component")
        return
    if method(component, 3, C.c_void_p)(HOST.pointer) != 0:  # IPluginBase::initialize
        print("  component initialize() failed")
        return
    controller = query(component, IID_IEDITCONTROLLER)  # single-component plug-in
    if not controller:
        ccid = C.create_string_buffer(16)
        method(component, 5, C.c_char_p)(ccid)  # IComponent::getControllerClassId
        controller = create(factory, ccid.raw, IID_IEDITCONTROLLER)
        if not controller or method(controller, 3, C.c_void_p)(HOST.pointer) != 0:
            print("  no edit controller")
            return
        connect(component, controller)

    n = method(controller, 8, restype=C.c_int32)()  # getParameterCount
    info = ParameterInfo()
    get_param = method(controller, 9, C.c_int32, C.POINTER(ParameterInfo))
    program_params = []
    for i in range(n):
        if get_param(i, C.byref(info)) == 0 and info.flags & K_IS_PROGRAM_CHANGE:
            program_params.append("%s (%d steps)" % (text(info.title), info.stepCount))
    print("  parameters: %d, program-change parameters: %s" % (n, ", ".join(program_params) or "none"))

    units = query(controller, IID_IUNITINFO) or query(component, IID_IUNITINFO)
    if not units:
        print("  no IUnitInfo: no program lists")
        return
    lists = method(units, 5, restype=C.c_int32)()  # getProgramListCount
    total = 0
    for li in range(lists):
        pl = ProgramListInfo()
        method(units, 6, C.c_int32, C.POINTER(ProgramListInfo))(li, C.byref(pl))
        total += pl.programCount
        print("  program list %d %r: %d programs" % (pl.id, text(pl.name), pl.programCount))
        if names:
            pname = String128()
            get_name = method(units, 7, C.c_int32, C.c_int32, C.POINTER(String128))
            shown = []
            for p in range(pl.programCount):
                get_name(pl.id, p, C.byref(pname))
                shown.append(text(pname))
            print("    " + " | ".join(shown[:12]) + (" ..." if len(shown) > 12 else ""))
    if not lists:
        print("  IUnitInfo, but no program lists")


def main():
    global HOST
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    HOST = _Host()
    bundle = sys.argv[1].rstrip("/")
    stem = os.path.splitext(os.path.basename(bundle))[0]
    lib = C.CDLL(os.path.join(bundle, "Contents", "x86_64-linux", stem + ".so"), mode=os.RTLD_LAZY)
    lib.ModuleEntry.restype, lib.ModuleEntry.argtypes = C.c_bool, [C.c_void_p]
    if not lib.ModuleEntry(None):
        sys.exit("ModuleEntry failed")
    lib.GetPluginFactory.restype = C.c_void_p
    factory = lib.GetPluginFactory()
    get_info = method(factory, 5, C.c_int32, C.POINTER(PClassInfo))
    for i in range(method(factory, 4, restype=C.c_int32)()):
        ci = PClassInfo()
        get_info(i, C.byref(ci))
        if ci.category.decode(errors="replace") != "Audio Module Class":
            continue
        print("%s: %s" % (stem, ci.name.decode(errors="replace")))
        sys.stdout.flush()
        probe(factory, C.string_at(C.addressof(ci), 16), ci.name, "--names" in sys.argv)
        sys.stdout.flush()
    os._exit(0)  # skip the plug-in's static destructors: some crash without a terminate() first


if __name__ == "__main__":
    main()
