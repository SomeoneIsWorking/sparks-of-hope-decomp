# Jobs

Addresses are in `main` (base 0); names are those of `config/symbols/main.txt`.

## Workers

- `jobs_set_worker_counts` (0x14db40) starts the workers: 3 for short tasks ("Short Task", priority 36, worker i on core i) and 2 for
  long ones ("Long Task", priority 59). Its only call with workers is at 0x281b00.
- A worker keeps its index + 1 in a word of its thread-local storage (+0x74), so `jobs_current_worker` (0x14e80c) gives -1 elsewhere.
- The core of a worker is left out when the process may not use it.

## Pools

`g_job_pools` has one pool of 0x140 bytes for each kind of task:

| offset | meaning |
|---|---|
| +0x00, +0x40, +0x80 | the queues of workers 0 to 2 |
| +0xc0 | the shared queue |
| +0x100 | how many workers |
| +0x104 | the worker whose turn is next |
| +0x108 | the workers are to stop |

A queue is a list (+0), a flag that its worker is awake (+8) and a semaphore (+0x10). `jobs_take` (0x14d790) looks in the worker's own
queue, then in those of the others, then in the shared one. The shared queue is made like the rest, so a pool can have a fourth
worker: its own queue is then the shared one. A fifth would write over the counts.

## What is sized by the count

Of the data kept for each worker, all that has been read is made on the heap for `jobs_short_worker_count` (0x14e7f4) + 1, except
`g_worker_graphics_contexts`: it has three places, other data follows at 0x870dae0, and only `graphics_thread_context` (0x3cb7e4) reads
it. That function uses 0x870da70 instead on a thread whose byte at +0x81 of its thread-local storage is set.
