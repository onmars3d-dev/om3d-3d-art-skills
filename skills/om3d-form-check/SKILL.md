---
name: om3d-form-check
description: Check the silhouette, form and proportions of a 3D model against its concept art, before topology, UVs, rigging or paying for AI images or meshes. Use when building from concept art or references, when a block-out or part "looks off", too big, too small, too blocky or too thin, when parts clip or don't fit together, when a mirrored model shows a point or crease down the middle, or when planning or reviewing image-to-3D meshes.
---

# OM3D Form Check

These rules come from taking a motorbike from concept art to a rigged, driving asset in Unreal, and from the mistakes made along the way. Work in this order: **silhouette, form, proportions, then detail.** Don't move on while an earlier one is wrong, because every later step copies the mistake.

## Before building

1. **Pick the outline that wins.** Ask the artist which part's silhouette matters most. When something clips it, the neighbor gets shorter or gives way. That outline stays.
2. **Set the scale from one known part** (a wheel, a door, a hand) and write the other sizes as ratios of a visible part. "The rear end is 1.4 times the hub cap's height" can be checked in any picture.
3. **Decide which view sets which size.** Concept views often disagree. A good start: the side view sets heights and lengths, the three-quarter views set widths. Write it down so it isn't argued again on every part.
4. **Block out the whole object at real size** before refining any part. A part only looks too thin once its neighbors are there.

## Checks, every round

Match a camera to each concept picture, render the model from it, and show both side by side and overlaid. Then go through all of these:

| Check | How |
|---|---|
| Every view | The concept's own views, plus front, back, side **and straight from above**. A nose can look round from the side and still come to a point from the top. |
| Whole edges | Trace the full outline of each part, not only the spot that was changed. State the gap in mm or pixels. |
| Empty shapes | Measure the gaps between parts too: fender to tire, arm to wheel. A fender sitting too close to the tire makes the whole rear look wrong, even when the fender itself is right. |
| Growth and taper | Follow where a shape gets thicker and thinner. Right length with the thickest point in the wrong place is still the wrong shape. |
| Center line | Run `scripts/center_line_check.py`. Nothing should show down the middle: no point, crease or gap. |
| Moving parts | Step through the full range and report the smallest gap for each pair. |
| Same mistake elsewhere | After each fix, look for the same problem on the other parts before calling it done. |

An overlap percentage is not a pass. A whole-object score above 90 can hide one part that's clearly wrong, so score parts on their own and look at the overlay.

If the model fits one view and misses in another, project the measured line into both pictures. If the line itself doesn't line up, the concept views disagree. Go back to the rule from step 3.

## AI images and meshes

- **Get the shape right before paying for a mesh.** The mesh copies the picture's mistakes.
- **Make every new image from the concept art.** If the mesh service needs views the concept doesn't have (front, back), generate each one from the concept itself, never from another generated view. Errors add up with every pass. Check each new view against the concept before it goes to the mesh.
- **Image models are good at form and finish, and guess sizes.** After one or two tries, correct the picture with a script (stretch, move) and measure it again.
- **Start the prompt with the silhouette**, in words that rule out the usual mistake: "a wedge that grows toward the rear, not a spindle".
- **All views of one object need the same outline and holes.** If you have a front and a back view, mirror one and compare them before meshing.
- **Mesh the whole object first, then split it.** One mesh from one image set, correct its proportions, then split it by what moves together. Parts meshed one at a time can each look good and still not belong together.
- **Rebuild simple moving parts as clean geometry:** tires, discs, rods, hoses, guards. Keep the generated mesh for the organic forms.
- **Look at a raw mesh from all six sides first.** Check for turned, doubled or torn pieces, and for faces pointing inward. A two-sided preview hides those.
- **Generated textures have light and shadow baked in.** Plan to repaint the flat materials.

## Working with the artist

- When they say something looks off, measure that part against the concept first. They're usually right, and the number tells you how far to go.
- Before the shape is final, get it reviewed by someone who didn't make it (another person, or a fresh agent). Give them the concept and the measurements, not your opinion.
- Say what is still rough. Stop polishing a block-out once it does its job as a size guide.
- Ask before every paid job, with the cost.
- Work on a copy, and save before scripted edits.

## Files

- `scripts/center_line_check.py`: read-only check for a point, crease or gap on the symmetry line of the selected meshes, printed as JSON. It measures the finished surface with modifiers applied. Set `AXIS` and `CENTER` at the top if the model isn't mirrored across world X at 0. It needs edges on the center line, so remeshed and scanned surfaces still have to be judged from above by eye.
