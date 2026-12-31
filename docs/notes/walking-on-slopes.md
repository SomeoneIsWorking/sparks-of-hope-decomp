# Walking on slopes

The first part is read from the game's animation files, the second from the program and runs.

- Each hero's walk and run on the ground come from the animation graph `chr_her_locomotion_fm`. It blends three clips by the slope under
  the hero: level, 45 degrees up and 45 degrees down. A small slope is therefore mostly the level clip with a little of another.
- The slope the graph blends by is a smoothed one (`Locomotion_LerpedSlopeValueInAngles`).
- Every hero's three clips have the same length. Rabbid Peach's walk is 0.8 s, her run 1.0 s, and the run also serves as her sprint.
- Her three clips are in step with each other, walk and run, up and down, so the blend itself mixes the same moment of the skip.
- Her slope walks lack only bones of the eyes and of her missiles.
- Leaving the ground and slipping down a slope are other states of the same graph.

A clip file (`.anim`) starts with `ANIM`: length in seconds at 12, number of frames at 16, number of bones at 36, then the counts of moving
and of still channels. The last frame repeats the first in a clip that loops. Bone names are at the end, in an order of each file's own.

## Idle, Walk, Run, Sprint

- Each step the program takes a hero's speed and picks the fastest of `Idle`, `Walk`, `Run` and `Sprint` whose limit is below it. The leading hero does it at
  0x1a9e368, those who follow at 0x2535a50. There is no margin between coming and going: the code has one of 0.01, which only movement backwards uses.
- `Run` starts at about 6.5 for the leading hero and about 6.76 for Rabbid Peach following, `Sprint` at 8.0 leading.
- `hero_speed_history_add` keeps the last four steps in a ring of 16 bytes each: at +4 + 16 * n the stick, the speed, 1.0 and a flag; at +0x44 the place of the next. When speed falls
  three steps in a row the hero plays `Brake`. The history is wiped when the stick, or a follower's wished speed in its place, drops.
- At 30 steps a second the speed changes evenly. At 60 that of a follower goes up and down by about 0.17 from step to step, though evenly over two. Going up a slope of
  14 to 17 degrees slows Rabbid Peach to her limit, and there `Walk` and `Run` take turns at every step. Going down she is faster than that.
- The smoothing of the slope (`myLerpFactorForLerpedSlopeInAngles`) goes by time, not by step.
