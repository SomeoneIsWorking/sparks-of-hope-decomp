# Films

Addresses are in `main` (base 0); names are those of `config/symbols/main.txt`. The game plays its films with Bink.

## Threads

The first film starts two threads that stay: "Bink Snd" (`bink_sound_thread`, 0x3535aa0) and "Bink IO" (`bink_file_thread`,
0x3535d10). Both walk the list at `g_bink_films` under `g_bink_films_mutex`.

## Mutexes

A mutex is 0x80 bytes; +0x78 points to its body, aligned to 16:

| offset in the body | meaning |
|---|---|
| +0x00 | the system's mutex |
| +0x20 | a condition variable |
| +0x28 | the thread that holds it; the top bit says that others wait |
| +0x30 | how often that thread holds it |
| +0x34 | 0x30000 once `bink_mutex_create` (0x3553d30) is done, 0 after `bink_mutex_destroy` (0x3553d80); never checked |

A film has three: +0x3a0 for its data, +0x460 for its file and +0x520 for its sound.

## A race in the player

`bink_open` (0x35321d0) puts a film with sound on the list (0x3533954) before it creates the film's file mutex (0x35330c4). The
file thread of an earlier film may walk the list in between; `bink_mutex_try_lock` (0x3553e10) then reads through the null
pointer at +0x78. All its callers handle a mutex that is busy.
