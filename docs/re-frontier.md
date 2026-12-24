# Sparks of Hope RE frontier

## SH-00: Identify the build
- status: grounded
- evidence: build id `5b76a43b231e0640521ac66203f7c178` in the header of `main` (docs/prior-art.md).

## SH-01: What limits the frame rate
- status: grounded
- deps: SH-00
- evidence: docs/notes/frame-rate.md; in the running game 60 in `g_fps_option_most` gives 60 pictures a second on the title screen and 30 gives 30.

## SH-02: The clock follows real time
- status: partial
- deps: SH-00
- evidence: `timer_begin_frame`; in the running game, on Beacon Beach, game time over real time is 0.998 to 1.006 over 6 s at both rates.
- gap: whether every system steps by it (the constants of 1/30 s).

## SH-04: The film player's race
- status: grounded
- deps: SH-00
- evidence: docs/notes/films.md; one start in 120 of the port stopped in bink_mutex_try_lock with a null body, called by bink_file_thread.

## SH-05: The collector threads' race
- status: grounded
- deps: SH-00
- evidence: docs/notes/collectors.md; one start of the port stopped in load_object_gc_thread's first event_wait, while the thread that started it was in event_make_system_event.

## SH-03: Function boundaries
- status: partial
- evidence: 384,325 entries in `main`'s own unwind table (`tools/progress.py`).

## SH-06: How the engine's threads share the cores
- status: grounded
- deps: SH-00
- evidence: docs/notes/threads.md; the priorities and cores are those of the running game's threads.
