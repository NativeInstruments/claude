#!/usr/bin/env node
// Draws on both Maschine+ displays through the framebuffers of the display driver, in either of its layouts:
//   dual    (developer image)              /dev/fb0 left and /dev/fb1 right, 480x272 each
//   single  ("ni-mh1071-display on")       /dev/fb0, both displays side by side, 960x272
// The pixels are XRGB8888; the driver converts them to the displays' RGB565. The framebuffers are found by name, so
// other framebuffers on the system do not matter.
// Needs group video or root, and nobody else drawing: on the developer image stop the demo and the text console
// first (systemctl stop ni-maschine-plus-demo ni-mh1071-console), and start them again afterwards.
// Usage: node fb-demo.js [seconds]
'use strict';
const fs = require('fs');

const WIDTH = 960, HEIGHT = 272, HALF = WIDTH / 2;    // both displays as one picture

// The framebuffers by driver name: {name: {dev, width, height, stride}}
function framebuffers() {
    const found = {};
    for (const entry of fs.readdirSync('/sys/class/graphics').filter((e) => /^fb\d+$/.test(e))) {
        const sys = `/sys/class/graphics/${entry}/`;
        const [width, height] = fs.readFileSync(sys + 'virtual_size', 'utf8').trim().split(',').map(Number);
        const bpp = Number(fs.readFileSync(sys + 'bits_per_pixel', 'utf8'));
        const stride = Number(fs.readFileSync(sys + 'stride', 'utf8'));
        if (bpp !== 32) continue;
        found[fs.readFileSync(sys + 'name', 'utf8').trim()] = {dev: `/dev/${entry}`, width, height, stride};
    }
    return found;
}

// Where each half of the picture goes: [{fd, x0, stride}], x0 the first column of the picture it shows
function outputs() {
    const fbs = framebuffers();
    if (fbs.ni_mh1071_displ)
        return [{fd: fs.openSync(fbs.ni_mh1071_displ.dev, 'r+'), x0: 0, width: WIDTH, stride: fbs.ni_mh1071_displ.stride}];
    if (fbs.ni_mh1071_dsp_l && fbs.ni_mh1071_dsp_r)
        return [['ni_mh1071_dsp_l', 0], ['ni_mh1071_dsp_r', HALF]].map(([name, x0]) =>
            ({fd: fs.openSync(fbs[name].dev, 'r+'), x0, width: HALF, stride: fbs[name].stride}));
    throw new Error('no framebuffers of the display driver: load it (developer image) or run "ni-mh1071-display on"');
}

const xrgb = (r, g, b) => ((r & 255) << 16) | ((g & 255) << 8) | (b & 255);
const frame = Buffer.alloc(WIDTH * HEIGHT * 4);
const outs = outputs();
for (const out of outs) out.buf = Buffer.alloc(out.stride * HEIGHT);

function draw(t) {
    for (let y = 0; y < HEIGHT; y++) {
        for (let x = 0; x < WIDTH; x++) {
            let c;
            if (x < HALF) {                            // left display: a moving colour gradient
                c = xrgb((x + t) & 255, (y * 255 / HEIGHT) | 0, (255 - x + t) & 255);
            } else {                                   // right display: colour bars
                const bar = Math.floor((x - HALF) / (HALF / 8));
                c = xrgb(bar & 1 ? 255 : 0, bar & 2 ? 255 : 0, bar & 4 ? 255 : 0);
            }
            frame.writeUInt32LE(c, (y * WIDTH + x) * 4);
        }
    }
    const s = 40, sx = Math.round((WIDTH - s) * (0.5 + 0.5 * Math.sin(t / 20))), sy = (HEIGHT - s) >> 1;
    for (let y = sy; y < sy + s; y++)                  // a white square sliding across both displays
        for (let x = sx; x < sx + s; x++) frame.writeUInt32LE(0xffffff, (y * WIDTH + x) * 4);
    for (const out of outs) {                          // each framebuffer gets its columns, row by row
        for (let y = 0; y < HEIGHT; y++)
            frame.copy(out.buf, y * out.stride, (y * WIDTH + out.x0) * 4, (y * WIDTH + out.x0 + out.width) * 4);
        fs.writeSync(out.fd, out.buf, 0, out.buf.length, 0);
    }
}

const seconds = Number(process.argv[2] || 5);
const start = Date.now();
let frames = 0;
const timer = setInterval(() => {
    draw(frames++ * 4);
    if (Date.now() - start > seconds * 1000) {
        clearInterval(timer);
        for (const out of outs) fs.closeSync(out.fd);
        const layout = outs.length === 2 ? 'dual' : 'single';
        console.log(`${layout} layout, ${frames} frames in ${seconds} s (${(frames / seconds).toFixed(1)} fps)`);
    }
}, 1000 / 30);
