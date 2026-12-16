// Runs a Cmajor processor with the Cmajor JIT (libCmajPerformer.so) and plays it on the Maschine+ audio interface
// (ALSA "hw:Plus", 4 channels S32_LE, 44.1 kHz, buffer 256 frames; snd_pcm_set_params picks a period of 64, and
// the loop renders and writes 128 frames at a time), from a SCHED_FIFO thread.
//
// Build (developer image):
//   g++ -std=c++17 -O2 -DCMAJOR_DLL=1 -I /data/cmajor/repo/include cmajor-alsa.cpp -o cmajor-alsa -ldl -lasound -lpthread
// Run, with the engine built from source (see the skill):
//   ./cmajor-alsa /data/cmajor/build/tools/CmajDLL/libCmajPerformer.so Pad.cmajor 10
#include "cmajor/API/cmaj_Engine.h"
#include <alsa/asoundlib.h>
#include <sys/mman.h>
#include <chrono>
#include <fstream>
#include <iostream>
#include <sstream>
#include <vector>

static constexpr unsigned rate = 44100, channels = 4, period = 128;

int main (int argc, char** argv)
{
    if (argc < 3) { std::cerr << "usage: cmajor-alsa <libCmajPerformer.so> <file.cmajor> [seconds]\n"; return 1; }
    double seconds = argc > 3 ? std::stod (argv[3]) : 10.0;

    if (! cmaj::Library::initialise (argv[1])) { std::cerr << "cannot load " << argv[1] << "\n"; return 1; }
    std::cout << "Cmajor " << cmaj::Library::getVersion() << "\n";

    std::ifstream file (argv[2]);
    std::stringstream source;
    source << file.rdbuf();

    auto t0 = std::chrono::steady_clock::now();
    cmaj::DiagnosticMessageList messages;
    cmaj::Program program;
    if (! program.parse (messages, argv[2], source.str())) { std::cerr << messages.toString() << "\n"; return 1; }

    auto engine = cmaj::Engine::create();
    engine.setBuildSettings (engine.getBuildSettings().setFrequency (rate).setMaxBlockSize (period));
    if (! engine.load (messages, program, {}, {})) { std::cerr << messages.toString() << "\n"; return 1; }
    auto outHandle = engine.getEndpointHandle ("out");
    if (! engine.link (messages)) { std::cerr << messages.toString() << "\n"; return 1; }
    auto performer = engine.createPerformer();
    auto t1 = std::chrono::steady_clock::now();
    std::cout << "compiled in " << std::chrono::duration<double, std::milli> (t1 - t0).count() << " ms\n";

    snd_pcm_t* pcm = nullptr;
    if (snd_pcm_open (&pcm, "hw:Plus", SND_PCM_STREAM_PLAYBACK, 0) < 0) { std::cerr << "cannot open hw:Plus (in use?)\n"; return 1; }
    if (snd_pcm_set_params (pcm, SND_PCM_FORMAT_S32_LE, SND_PCM_ACCESS_RW_INTERLEAVED, channels, rate, 0, 5805) < 0)
        { std::cerr << "cannot configure hw:Plus\n"; return 1; }
    snd_pcm_uframes_t bufferSize, periodSize;
    snd_pcm_get_params (pcm, &bufferSize, &periodSize);
    std::cout << "period " << periodSize << ", buffer " << bufferSize << " frames\n";

    sched_param param { 80 };                          // below the USB interrupt thread (85)
    if (sched_setscheduler (0, SCHED_FIFO, &param) != 0) std::cerr << "no real-time priority\n";
    mlockall (MCL_CURRENT | MCL_FUTURE);

    std::vector<float> stereo (period * 2);            // allocated before the loop
    std::vector<int32_t> block (period * channels);
    double worst = 0, total = 0;
    unsigned blocks = (unsigned) (seconds * rate / period), xruns = 0;

    for (unsigned b = 0; b < blocks; ++b)
    {
        auto start = std::chrono::steady_clock::now();
        performer.setBlockSize (period);
        performer.advance();
        performer.copyOutputFrames (outHandle, stereo.data(), period);
        for (unsigned i = 0; i < period; ++i)
            for (unsigned c = 0; c < channels; ++c)
                block[i * channels + c] = (int32_t) (std::clamp (stereo[i * 2 + (c & 1)], -1.0f, 1.0f) * 2147483520.0f);
        double us = std::chrono::duration<double, std::micro> (std::chrono::steady_clock::now() - start).count();
        worst = std::max (worst, us);
        total += us;

        if (snd_pcm_writei (pcm, block.data(), period) < 0) { ++xruns; snd_pcm_prepare (pcm); }
    }
    snd_pcm_drain (pcm);
    snd_pcm_close (pcm);
    double budget = 1e6 * period / rate;
    std::cout << blocks << " blocks, " << xruns << " xruns; render average " << total / blocks << " us, worst "
              << worst << " us of " << budget << " us per period\n";
}
