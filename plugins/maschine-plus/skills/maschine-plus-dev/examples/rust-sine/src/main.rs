// A sine tone on the Maschine+ audio interface: ALSA "hw:Plus", 4 channels S32_LE at 44.1 kHz, period 128 frames,
// buffer 256 (Maschine's settings), from a SCHED_FIFO thread with locked memory.
// Needs group audio (or root) and nobody else holding the interface: stop Maschine or the demo first.
// Usage: maschine-sine [frequency] [seconds]
use alsa::pcm::{Access, Format, HwParams, PCM};
use alsa::{Direction, ValueOr};

const RATE: u32 = 44_100;
const CHANNELS: usize = 4;
const PERIOD: usize = 128;

fn make_realtime(priority: i32) {
    unsafe {
        let param = libc::sched_param { sched_priority: priority };
        if libc::sched_setscheduler(0, libc::SCHED_FIFO, &param) != 0 {
            eprintln!("no real-time priority (run as root or give the service LimitRTPRIO=)");
        }
        if libc::mlockall(libc::MCL_CURRENT | libc::MCL_FUTURE) != 0 {
            eprintln!("could not lock memory (LimitMEMLOCK=)");
        }
    }
}

fn main() -> Result<(), alsa::Error> {
    let args: Vec<String> = std::env::args().collect();
    let freq: f64 = args.get(1).and_then(|s| s.parse().ok()).unwrap_or(440.0);
    let seconds: f64 = args.get(2).and_then(|s| s.parse().ok()).unwrap_or(2.0);

    let pcm = PCM::new("hw:Plus", Direction::Playback, false)?;
    {
        let hw = HwParams::any(&pcm)?;
        hw.set_access(Access::RWInterleaved)?;
        hw.set_format(Format::s32())?;
        hw.set_channels(CHANNELS as u32)?;
        hw.set_rate(RATE, ValueOr::Nearest)?;
        hw.set_period_size(PERIOD as i64, ValueOr::Nearest)?;
        hw.set_buffer_size(2 * PERIOD as i64)?;
        pcm.hw_params(&hw)?;
    }
    let hw = pcm.hw_params_current()?;
    println!("{} Hz, period {} frames, buffer {} frames", hw.get_rate()?, hw.get_period_size()?, hw.get_buffer_size()?);

    make_realtime(80); // below the USB interrupt thread (85)
    let io = pcm.io_i32()?;
    let mut block = vec![0i32; PERIOD * CHANNELS]; // allocated once, before the loop
    let step = 2.0 * std::f64::consts::PI * freq / RATE as f64;
    let mut phase = 0.0f64;
    let mut xruns = 0;
    let periods = (seconds * RATE as f64 / PERIOD as f64) as usize;

    for _ in 0..periods {
        for frame in block.chunks_exact_mut(CHANNELS) {
            let v = (phase.sin() * 0.25 * i32::MAX as f64) as i32; // -12 dB
            frame.fill(v);                                       // the same signal on all four outputs
            phase += step;
            if phase > 2.0 * std::f64::consts::PI { phase -= 2.0 * std::f64::consts::PI; }
        }
        if let Err(e) = io.writei(&block) {
            xruns += 1;
            pcm.try_recover(e, true)?;
        }
    }
    pcm.drain()?;
    println!("{} periods, {} xruns", periods, xruns);
    Ok(())
}
