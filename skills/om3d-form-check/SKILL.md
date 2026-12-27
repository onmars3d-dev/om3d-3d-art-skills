---
name: om3d-form-check
description: Build a blockout first, then check silhouette, form, proportions and rig pivots of a 3D model against its concept art, before detail modeling, topology, UVs, rigging or paying for AI images or meshes. Use when starting a model from concept art or references, when a blockout or part "looks off", too big, too small, too blocky or too thin, when parts clip or don't fit together, when a mirrored model shows a point or crease down the middle, when handles, racks, brackets or suspension parts need believable mounts, when springs, shocks or rubber boots have to move, or when planning or reviewing image-to-3D meshes.
---

# OM3D Form Check

These rules come from taking a motorbike from concept art to a rigged, driving asset in Unreal, and from the mistakes made along the way. Start with a blockout of the whole object and work in this order: **silhouette, form, proportions, pivots, then detail.** Don't move on while an earlier one is wrong, because every later step copies the mistake.

## Before building

1. **Pick the outline that wins.** Ask the artist which part's silhouette matters most. When something clips it, the neighbor gets shorter or gives way. That outline stays.
2. **Set the scale from one known part** (a wheel, a door, a hand) and write the other sizes as ratios of a visible part. "The rear end is 1.4 times the hub cap's height" can be checked in any picture.
3. **Decide which view sets which size.** Concept views often disagree. A good start: the side view sets heights and lengths, the three-quarter views set widths. Write it down so it isn't argued again on every part.
4. **Block out the whole object at real size** before any part gets detail. Simple shapes with the right outlines, sizes and positions: no bevels, bolts, text or Sub-D. Every part that will move is its own object. A part only looks too thin once its neighbors are there. The same goes when several people or agents model in parallel: everyone hands in the simple version of their part first, and it gets checked as one object.

## Before any detail: the blockout has to pass

1. **Form and proportions** match the concept in every view (all the checks below).
2. **The pivots are set.** Every wheel, hinge, joint and steering part has its pivot as the object's origin, with the hinge or aim axis on a local axis. Write position, axis and range of each one in a table. The rig reads the same numbers later.
3. **It moves on a test rig.** Build a quick armature in Blender on the simple shapes: one bone per moving part, constraints for what is linked in real life (arms, rods, shocks, springs, axles), limits on every range. Take each part through its full range, and in combination too: steering while the suspension is compressed, a door open next to a turned wheel. List the smallest gap of every pair that comes close. Fix what collides now, by moving the joint or changing the shape. After detailing, the same fix means redoing finished parts.
4. **The artist has seen it** from the concept's own views plus front, side, top and back, and has seen it move.

### Mechanics: the pictures don't know how it works

Concept art shows how machinery looks, not how it works. Arms end in nowhere, shocks miss their mounts, hinges sit where nothing can turn, and one view shows a different axle than the next. Treat everything mechanical in it as a look, not as a plan.

- Fill the gaps with how the real thing works: a wheel needs a hub, a knuckle and something that carries it. A shock needs two mounts and enough stroke for the travel. A driveshaft needs length change and two joints. A door needs one straight hinge axis.
- You may leave the concept where it can't work mechanically. Keep the silhouette and the character, change the mechanism, and write down each change with its reason so the artist can veto it.
- Pick known layouts (double wishbone, solid axle with links, rack and pinion) over invented ones, and check them with numbers: rod lengths stay constant, shock stroke covers the travel, joint angles stay realistic.
- Make it stout enough. Take the thickness of arms, shocks and links from photos of real vehicles in the same class, not from the render. Thin parts under a heavy body look like a toy.

### Springs, shocks and boots: nothing gets scaled

Stretching or scaling a part along its axis changes its thickness, and the eye catches it at once. That includes a Stretch To on the mesh. Plan the parts for this while you model them.

- **Coil spring:** two bones, one at each seat, and skinning. Each ring of points around the wire gets one single weight: its share of the way from the lower seat to the upper one. The coils close up and the wire keeps its thickness. The flat end coils follow their seat completely.
- **Shock absorber:** tube and rod are two rigid parts. Each has its bone at its own mount and aims at the other, and the rod slides into the tube. The stroke has to cover the whole travel.
- **Rubber boots, sleeves and hoses:** the end rings stay rigid on what they're clamped to. The folds between them share the movement ring by ring, with one weight per ring.
- **Check it in numbers** through the full travel: wire thickness within 2 percent, more than 2 mm between the coils when fully compressed, rod still in its tube when fully extended.

## While detailing: mounted, not clipped

A part that disappears into a panel, or hovers over it, makes the whole model look fake. Say in one sentence what holds each part. If you can't, it isn't finished.

- **Every part has a foot:** a pad, flange, tab or welded plate. Its contact face follows the surface under it and lies on it, 0 to 0.3 mm away. Measure that. Pictures hide both a part that's sunk in and one that floats.
- **Fasteners sit on the flat of the foot,** with the washer fully on it, in a place a tool can reach. One size for each kind of fastener on the whole object, and no more bolts than the job needs.
- **On painted sheet metal,** 2 mm of rubber under the foot, sticking out 1 to 2 mm all around, makes the contact believable.
- **On a frame,** the plate follows the rail's slope and is no wider than the rail, or it gets a gusset.
- **Pipes, straps and hoses end in a union, a clamp or a grommet,** never inside a wall.
- **A foot stands on one part.** Nothing bridges a panel gap.
- **Handles, hinges and locks show their axis:** barrel, pin, and room to turn.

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
| Contact | For every pair of parts that touch: the distance between the contact faces, and whether one cuts through the other. Give both parts loud colors and look close. |
| Same mistake elsewhere | After each fix, look for the same problem on the other parts before calling it done. |

An overlap percentage is not a pass. A whole-object score above 90 can hide one part that's clearly wrong, so score parts on their own and look at the overlay.

**Save the cameras.** Keep every view you look through as a fixed camera, close-ups included, and render the same ones after each change. Whoever reviews next uses them too, and before and after can be compared.

If the model fits one view and misses in another, project the measured line into both pictures. If the line itself doesn't line up, the concept views disagree. Go back to what you wrote down about which view sets which size.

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
- Say what is still rough. Stop polishing a blockout once it does its job.
- Ask before every paid job, with the cost.
- Work on a copy, and save before scripted edits.

## Files

- `scripts/center_line_check.py`: read-only check for a point, crease or gap on the symmetry line of the selected meshes, printed as JSON. It measures the finished surface with modifiers applied. Set `AXIS` and `CENTER` at the top if the model isn't mirrored across world X at 0. It needs edges on the center line, so remeshed and scanned surfaces still have to be judged from above by eye.
