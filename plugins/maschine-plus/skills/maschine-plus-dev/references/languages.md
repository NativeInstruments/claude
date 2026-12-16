# Languages on each image

The target is **x86-64 Linux, glibc 2.35** (Yocto kirkstone), with no AVX. A binary built against glibc 2.36 or newer
(Debian 12 bookworm is 2.36, Ubuntu 24.04 is 2.39) fails to load with `GLIBC_2.3x not found`; build on the developer
image, with the Maschine+ SDK, against an older distribution (Ubuntu 22.04 is 2.35), or statically.
Check a binary on the Mac: `objdump -T x | grep -o 'GLIBC_[0-9.]*' | sort -uV | tail -1`.

| language | release image | developer image |
|---|---|---|
| Python | **3.10** with the full standard library, `pip3` 22, `dbus`, `gi` (PyGObject), `psutil`, `pexpect`, Robot Framework; **no numpy**, no compiler for C extensions | 3.10, same modules plus the `-dev` files (`Python.h`): C extensions and `pip install` of source packages build; a venv in `/data` works (`python3 -m venv /data/venv`, pip 23; checked 2026-12-09) |
| C, C++ | no compiler; run binaries built elsewhere | **gcc/g++ 11.5**, CMake 3.26, Ninja 1.10, make 4.3, autotools, pkg-config, binutils; headers and link libraries of every library on the image (`dev-pkgs`: ALSA, libusb, cairo, …); kernel headers for out-of-tree modules (`/lib/modules/$(uname -r)/build`); static `libstdc++` |
| Go | run static binaries built elsewhere | **Go 1.17.13** (kirkstone); newer Go: download the official linux-amd64 tarball into `/data` |
| Node.js | an official binary runs once the loader is found (below) | none installed; **nvm** works: Node 26.15 LTS, 25-35 s to install, 270 MB in `/data/nvm` (checked 2026-12-09) |
| Rust | binaries built on the developer image run (they use `/lib/ld-linux-x86-64.so.2` and glibc ≤ 2.35) | none installed; **rustup** works: Rust 1.100.1, 1-2.5 min to install, 620 MB in `/data`; the `alsa` crate builds against the image's headers (checked 2026-12-09) |
| Cmajor | the JIT host and `libCmajPerformer.so` built on the developer image should run (not tried; they need only libraries the release image has) | the `cmaj` command-line tool cannot be built or run (it needs GTK 3 and WebKit2GTK, which the image lacks); the **JIT engine `libCmajPerformer.so` builds from source** in 4.5 min against Cmajor's prebuilt LLVM, needs only the image's own libraries, and plays a patch through ALSA from your own C++ host (checked 2026-12-05) |
| shell | busybox `sh` plus `bash`, `perl` | bash, perl, coreutils, util-linux |
| Lua | no | no |

**The loader path.** The Maschine+ system keeps the dynamic loader in `/lib` only: there is no
`/lib64/ld-linux-x86-64.so.2`, which nearly every prebuilt Linux x86-64 binary (Node, the Cmajor tools, most
downloads) names as its interpreter. Such a binary fails with a misleading `No such file or directory`. Check with
`readelf -l <binary> | grep interpreter`.
Fixes:

- developer image: links the loader into `/lib64`, so such binaries run;
- release image (read-only rootfs, replaced by updates): start it through the loader,
  `/lib/ld-linux-x86-64.so.2 /ni/node/bin/node app.js`, or rewrite the interpreter with `patchelf --set-interpreter
  /lib/ld-linux-x86-64.so.2` before copying it over (patchelf on the Mac or a Linux machine);
- binaries compiled on the developer image (gcc, cargo) already use `/lib/ld-linux-x86-64.so.2`.

Notes (versions checked on the developer image on 2026-12-04; "not tried" means nobody has run it on the device yet):

- **Python is the quickest start on both images**: no build step, `ctypes` reaches every C library on the image
  (`libasound.so.2`, `libcgos.so`, libc's `ioctl` for usbfs and the framebuffer). The demo
  (`/usr/bin/ni-maschine-plus-demo`) uses only the standard library.
  On the release image, `pip3 install --target <dir>` of pure-Python wheels into `/ni` (see
  [emmc-deploy.md](emmc-deploy.md)) should work (not tried). Packages with C extensions need manylinux wheels for
  glibc ≤ 2.35, x86-64.
- **Go cross-compiles from the Mac** with no setup: `GOOS=linux GOARCH=amd64 CGO_ENABLED=0 go build`, copy the binary,
  run it. With cgo (ALSA through C), build on the developer image, or with the Maschine+ SDK's compiler and sysroot
  (`CC=$CC CGO_ENABLED=1 go build` after sourcing its `environment-setup-*`).
- **Rust**: `curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | RUSTUP_HOME=/data/rustup CARGO_HOME=/data/cargo
  sh -s -- -y --profile minimal --no-modify-path`, then `export RUSTUP_HOME=/data/rustup CARGO_HOME=/data/cargo
  PATH=/data/cargo/bin:$PATH`. Example: `examples/rust-sine` (a sine on the audio interface through the `alsa` crate,
  real-time thread, 0 xruns), `cargo build --release` in 13-25 s on the device. Built on a computer, a Rust program
  links against that computer's glibc: on one newer than 2.35, set the linker to the Maschine+ SDK's `$CC`.
- **Node**: `export NVM_DIR=/data/nvm; mkdir -p $NVM_DIR; curl -fsSL
  https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | PROFILE=/dev/null bash; . $NVM_DIR/nvm.sh;
  nvm install --lts`. Each shell then
  needs `. /data/nvm/nvm.sh`; `nvm install` piped into another command runs in a subshell and leaves `node` off the
  `PATH`. Example: `examples/node/fb-demo.js` draws on both displays in either layout at 30 fps with no modules.
  Native addons build with the image's gcc.
- **Cmajor**: build the JIT engine from source on the developer image (checked 2026-12-05 with tag 1.0.3209):
  1. Source with its submodules (choc, boost, clap); the submodule URLs are `git@github.com:`, which the device
     cannot use, so switch them to https first:
     `git clone --depth 1 --branch <tag> https://github.com/cmajor-lang/cmajor.git /data/cmajor/repo; cd /data/cmajor/repo;
     sed -i 's#git@github.com:#https://github.com/#' .gitmodules; git submodule sync; git submodule update --init --depth 1 --jobs 6`.
  2. LLVM: Cmajor uses prebuilt LLVM 20 libraries from github.com/cmajor-lang/llvm (the commit is in
     `3rdParty/dependencies.cmake`). That repository holds every platform (5 GB); fetch only `release/linux/x64`
     (364 MB): `git init /data/cmajor/llvm; cd /data/cmajor/llvm; git remote add origin
     https://github.com/cmajor-lang/llvm.git; git sparse-checkout set release/linux/x64; git fetch --depth 1
     --filter=blob:none origin <full sha>; git checkout FETCH_HEAD` (a short sha is refused).
  3. In the top-level `CMakeLists.txt`, wrap `add_subdirectory(modules/plugin cmaj_plugin_wrappers)` in
     `if (BUILD_CMAJ OR BUILD_PLUGIN)`: the plug-in wrappers require GTK 3 even when only the library is built.
  4. `cmake -S . -B /data/cmajor/build -G Ninja -DCMAKE_BUILD_TYPE=Release -DBUILD_CMAJ=OFF -DBUILD_EXAMPLES=OFF
     -DCPM_llvm_SOURCE=/data/cmajor/llvm -DCMAJ_VERSION=<tag>`, then `ninja -C /data/cmajor/build -j3 CmajPerformer`
     (4.5 min, under 2 GB RAM). The result, `tools/CmajDLL/libCmajPerformer.so` (116 MB, 100 MB after
     `objcopy --strip-all --wildcard --keep-symbols tools/CmajDLL/exports.txt`), needs gcc 11's `GLIBCXX_3.4.29` and
     glibc 2.35: no extra libstdc++, no `LD_LIBRARY_PATH`. About 800 MB on `/data` for sources, LLVM and build.
  5. Build your host with `-DCMAJOR_DLL=1 -I /data/cmajor/repo/include` (without the define the loader functions stay
     undefined). Example: `examples/cmajor-jit` (`cmajor-alsa.cpp` and `Pad.cmajor`): the patch compiles in ~0.2 s,
     15 µs average, 20 µs worst per 128-frame block of a 2.9 ms period, 0 xruns.

  The official binary release (`cmajor.linux.x64.zip`) is the alternative to building: its `libCmajPerformer.so`
  works too, but needs gcc 12's libstdc++ (`GLIBCXX_3.4.30`) next to it, e.g. from Ubuntu 22.04's
  `libstdc++6_12.3.0-*_amd64.deb`, loaded with `LD_LIBRARY_PATH`. Its `cmaj` tool does not run (GTK, WebKit, JACK).
  For a product, generate C++ from the patch on a computer (`cmaj generate --target=cpp`) and compile that on the
  device: no JIT, no 100 MB engine.
- **C/C++ on a computer**: the **Maschine+ SDK** is the cross toolchain, with the device's headers and libraries
  (glibc 2.35) as its sysroot. It installs on an x86-64 or ARM64 Linux computer; on macOS and Windows it runs in a
  Docker container of Ubuntu 22.04. Maschine Plus Lab (on the device from system 2.4.0 on: `/usr/share/doc/ni-maschine-plus-lab/`) has
  the download and the steps on its page "Maschine+ SDK". A plain Ubuntu 22.04 container (glibc 2.35) also works
  for code that needs only common libraries. Linking against a library the release image
  does not have means shipping it next to the binary with `RPATH=$ORIGIN/…`.
- **What the release image can load**: the libraries of the release image, which the developer image also has
  (`/usr/lib`, `/lib`): ALSA, libusb, cairo, libxcb (and xcb-util), freetype, glib, gnutls, OpenSSL 1.1, libcurl,
  libxml2, SQLite, libsamplerate, ICU, zlib and others. Anything the developer image has only as a `-dev` dependency
  (for example `libpython3.10.so` for embedding) check on the release image before relying on it:
  `ls /usr/lib /lib | grep <name>`.
