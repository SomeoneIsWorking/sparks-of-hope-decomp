# What the code asks of the processor

Counted over the text of update 1.6.2225577, for running it as it is on another ARM64 processor. The build is for ARMv8.0: no LSE atomics.

| | `main` | `sdk` |
|---|---|---|
| instructions | 16.2 million | |
| x18 as an ordinary register | 45,209, on 3,670 pages of 4 KB | 13,864 |
| exclusive loads and stores | 176,687 | |
| `svc` | 197, all 0x26 (`Break`) | 76 |
| `mrs` of `TPIDR_EL0` | 1,411 | |
| `mrs` of `TPIDRRO_EL0` | | 109 |
| `mrs` of `CNTPCT_EL0` | | 42 |
| cache instructions | | 5 |

- The compiler treated x18 as any other register, so a system that keeps x18 for itself, such as macOS, cannot run the code unchanged.
- **Floating-point mode**: `main+0x46750` and the thread hooks at `main+0x36e9510` and `main+0x36e9530` set bit 24 of FPCR, which flushes tiny numbers to
  zero. A thread the console creates takes the mode of its creator, so worker threads flush too.
