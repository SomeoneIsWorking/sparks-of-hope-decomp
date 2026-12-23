# Frame rate

Addresses are in `main` (base 0); names are those of `config/symbols/main.txt`.

## The limit

- `application_run_frame` (0x2837f8) starts every frame by clearing the application's least rate (+0x21c, 0) and most rate
  (+0x224, the largest float), each with its priority (+0x219, +0x220). It then passes `g_fps_option_least` and
  `g_fps_option_most` to `application_set_rate_limits` (0x2845b4) with priority 1.
- The game's modes call the same function with priority 0 (0x284384 passes the strictest of the active modes). A higher
  priority replaces a lower one; equal ones keep the stricter value; a value below 0 is ignored.
- The command line writes both options: `fpslimit <n>` gives n, `nofpslimit` and `perfstudio` give 1000000 and set
  `g_no_fps_limit`.
- At the end of the frame the most rate goes to the swapchain (+0x14); 0 becomes 60.

## From the limit to the display

`swapchain_present` (0x3e6dec) chooses NVN's present interval:

| most rate | interval |
|---|---|
| above 30, but not the largest float | 1 |
| no limit (the largest float) | 2 |
| 5 to 30 | 2, after waiting out the rest of the period |
| two scale factors at +0xc and +0x10 both 1 | 0 |

The retail game sets no limit, so it runs at interval 2: 30 pictures a second.

## The clock

`timer_begin_frame` (0x14245c) works on the timer at `g_timer`:

| offset | type | meaning |
|---|---|---|
| +0x00 | pointer | the last seven frame times, doubles |
| +0x08 | double | game time in seconds |
| +0x10 | int | the next of the seven to replace |
| +0x14 | float | shortest frame, from `timer_set_max_rate` (0x142844) |
| +0x18 | float | longest frame, from `timer_set_min_rate` (0x142868), 5 a second |
| +0x1c | float | fixed step, used when above 0 |
| +0x20 | byte | game time is running, from `timer_set_running` (0x14288c) |
| +0x24 | float | speed |

The step is the mean of the last seven measured frames, between 0 and 2 s, so the game's speed does not follow the rate. What
reads +0x14 and +0x18 is not found yet.

## Constants of 1/30 s

31 places load 1/30 as an immediate. The 13 read so far are thresholds on summed real time, curve sampling and default
values. 0x19cd22c adds 1/30 to a time and is not understood.
