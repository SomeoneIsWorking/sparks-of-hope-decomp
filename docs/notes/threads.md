# Threads

Addresses are in `main` (base 0); names are those of `config/symbols/main.txt`. The workers are in [jobs.md](jobs.md).

## Classes

The engine gives each thread a class, kept at +0x10 of its thread-local storage. The table at 0x730cbf4 turns it into the system's priority:

| class | priority | who |
|---|---|---|
| 0 | 28 | |
| 1 | 29 | the two drawing threads |
| 2 | 36 | the main thread and the workers for short tasks |
| 3 | 45 | |
| 4 | 59 | the workers for long tasks, loading |

`thread_set_class` (0x153250) sets the calling thread's; the main thread calls it once, at `main_thread_class_argument` (0x2811bc).

## Cores

The engine names cores for its threads: worker i has core i, both drawing threads core 2, the main thread cores 0 and 1. Nothing asks
which core a thread is on: `main` does not import `GetCurrentCoreNumber`, and nothing in the `sdk` module calls it. So no data is kept for
each core.

## The drawing threads

`drawing_thread_main` (0x3ee594) takes lists from a queue and submits them, one thread for each of two queues. With an empty queue it tries
the queue's semaphore (`semaphore_wait`, 0x150794, with no time) and sleeps for 1 ms (`thread_sleep`, 0x1423f0), again and again. In the
winter world and on Beacon Beach that costs a picture less than 0.1 ms, as the thread then waits for the workers anyway.

A worker lets others of its priority run after about 0.1 ms of work, between two tasks.
