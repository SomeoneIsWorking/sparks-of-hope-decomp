# Walking on slopes

Read from the game's animation files, not watched in a run.

- Each hero's walk and run on the ground come from the animation graph `chr_her_locomotion_fm`. It blends three clips by the slope under
  the hero: level, 45 degrees up and 45 degrees down. A small slope is therefore mostly the level clip with a little of another.
- The slope the graph blends by is a smoothed one (`Locomotion_LerpedSlopeValueInAngles`).
- Every hero's three clips have the same length. Rabbid Peach's walk is 0.8 s, her run 1.0 s, and the run also serves as her sprint.
- Her three clips are in step with each other, walk and run, up and down, so the blend itself mixes the same moment of the skip.
- Her slope walks lack only bones of the eyes and of her missiles.
- Leaving the ground and slipping down a slope are other states of the same graph.

A clip file (`.anim`) starts with `ANIM`: length in seconds at 12, number of frames at 16, number of bones at 36, then the counts of moving
and of still channels. The last frame repeats the first in a clip that loops. Bone names are at the end, in an order of each file's own.
