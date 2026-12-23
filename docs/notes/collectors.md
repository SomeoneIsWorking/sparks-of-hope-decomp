# Collector threads

Addresses are in `main` (base 0); names are those of `config/symbols/main.txt`.

Two objects free resources on a thread of their own: "LoadObjectGC Thread" (`load_object_gc_create`, 0x33c110c) and
"RuntimeDataPackGC Thread" (`runtime_data_pack_gc_create`, 0x33f31a4). The thread waits for the object's event, looks at the lists,
and ends once the end flag is set.

| | event | end flag | thread |
|---|---|---|---|
| LoadObjectGC | +0xa0 | +0xb8 | 0x33c13dc |
| RuntimeDataPackGC | +0xc8 | +0xe0 | 0x33f348c |

## Events

An event is a pointer to the system's event (+0), its place in a table of ready ones or -1 (+8), a byte that says it was made
(+0xc) and a state (+0x10): 0 new, 3 being made, others ready. `event_wait` (0x1441f8) and `event_create` (0x14c7fc) both make the
system's event when the state is 0, and `event_create` sets the state to 0 first.

## A race at their start

Both functions start the thread and only then call `event_create` and clear the end flag. When the new thread reaches its first
`event_wait` before that, both make the system's event at once; the thread may find the byte at +0xc set and the pointer still null.

The engine starts threads through `thread_start_function` (0x14f8d0) and three more callers of 0x1529f8. All were read: the others
finish the thread's data first.
