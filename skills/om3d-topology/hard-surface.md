# Hard-surface panels

Rules from building complete vehicles as Sub-D panels with live modifiers. They fit anything made of large, smooth sheets with crisp edges: cars, fairings, armor, appliances. Sizes are for a car at real scale. Scale them with the object.

## Edge flow

- **Never pull or stretch an edge to make it fit.** Even quads, and long rows that run straight from edge to edge. A row that sags or wobbles shows up in the highlight.
- **Lay out the rows as design lines.** Find the two character lines a field lies between, divide the distance evenly at both ends, and run every row straight across. If the upper line rises, the rows fan out with it.
- **One cell size for the whole object.** Neighbors differ by 1.7 to 1 at most, and only support strips are narrow.
- **Every edge has a job.** It holds an outline, a bend or a hole. Take the others out, on parts without Sub-D too.
- **A body line is three edges plus a support loop on both sides,** over its whole length. Without the loops the next rows pull the three edges apart and the line goes soft.
- **Faces stay flat.** Measure the angle between the two halves of each quad: over 8 degrees look at it, over 12 degrees fix it. Where a corner has to twist, one more edge splits the twist.
- **A long edge is straight or one clean curve,** seen from the side and from above. Points read off a picture by hand wander by 1 to 2 mm, so put a smooth curve through them before you build on it.
- **A pocket gets a support ring of about 10 mm,** then a ring of normal faces. Squeezed into too few cells, it drags the panel around it in.
- **Where a panel narrows, end the extra columns in one place,** three into one, in a flat area away from the character lines.
- **Relax tools slide points, they don't design.** Lock the long rows to their line and let the points move only along it.

## Corners

- **Every point on a round corner sends its own line outward, square to the edge.** The loops run around the corner. Never drag the panel's grid lines around it.
- **As few points on the arc as hold its shape, and an even number of segments,** so that one point sits on the diagonal. Two segments, three points, is enough for most corners. Sub-D makes them round.
- **Corner of an opening** (window, door frame, pocket): split the grid's corner point into three points on the arc. The two outer ones go on as a row and a column of the panel. The middle one's line runs to the next crossing, one ring further out. The five-line pole sits there, on a flat face. With four segments, the extra point on the upright half of the arc goes on as a row, the one on the level half as a column.
- **Corner of the panel itself:** the support loop takes the turn with three points, and each gets its own line square to the edge.
- **The inner line gets as many points as the outer one,** otherwise one long kite is left in the corner.
- **A crisp corner in a Sub-D outline is two points,** 12 to 14 mm apart. One point alone comes out soft.
- **Sub-D cuts round corners by 1 to 2 mm.** Move the cage points until the finished edge lies on the outline, or gaps open at every corner.

## Hard edges and bevels

- **An edge that looks too soft needs a tighter bevel, not more cage.** Lower the Amount and add segments first. Going from 20 mm with 2 segments to 15 mm with 4 made one tailgate crisp without touching the model.
- **A bevel never ends on a corner.** When a weighted edge stops there, the modifier closes the point with a pole and a diamond-shaped quad, and the highlight breaks. Run the edge on until that spot lies on a flat face, or over the turned edge to its open border.
- **Use bevel weights on body panels, not an angle limit.** Each edge has its own radius then, and it's clear which lines are meant to be sharp.
- **Bevels that cross need similar radii.** A fillet runs to the next edge. It doesn't fade out in the open surface.
- **Two fillets need room.** On a plate, each edge gets less than half the thickness. 4.5 mm on both sides of an 8 mm plate turns the strip between them inside out.
- **No two points in the same place.** The Bevel modifier writes broken normals there.
- **One short edge shrinks every bevel of the object,** because the overlap clamp works on the whole object. Find the short edge instead of raising the width.

## Panels, gaps and thickness

- **One gap width per kind,** measured square to the edge: about 4 mm at doors, 5 mm at a hood. Build one line and offset it for the second part, so the width can't drift.
- **Panel edges turn inward,** about 20 mm deep with a 3 mm radius, and get a support row 8 to 9 mm inside the edge.
- **A gap is dark inside.** No daylight, no back faces. Let one part's turned edge get a second turn, a lip that stands behind the neighbor.
- **Housings are closed.** Lamp buckets, mirror shells and intakes get a back wall.
- **No two visible faces in one plane.** They flicker. Set one 0.3 mm higher or deeper.
- **Two colors are two parts** with a real seam between them. Nothing lies across a gap.
- **Thickness comes last:** Mirror, Bevel, Subdivision, then Solidify. Inward, 1.2 mm on sheet metal, rim off. That leaves the visible side exactly where it was. Use the rim only where you look into an open end. Solidify before the Bevel or the Subdivision changes the outside.
- **Then check face orientation** from outside, from inside, from below and with everything open. No red.

## Parts that meet

- **Stacked parts share their cross edges.** They follow the same outline, one on top of the other. The part with the finer detail leads, and the one under it takes the same cuts. A painted fender with bolt pockets leads the black band below it.
- **A part set into a panel takes the panel's points.** Lock, lamp, window, cover: it fills an opening, so the panel always leads, however detailed the inset part is. Same points along the shared outline, corner points included, and one line runs on from each into the panel. The inset part's own detail starts one ring further in.
- **Match the finished lines, not the cage.** In tight corners Sub-D moves a line several millimeters away from its cage point.
- **Round holes and bosses get one extra ring.** Without it the faces around them twist.
- **Seals may sink into the panel, slowly.** They keep one cross-section and nearly the same visible width along the whole run. They end with a taper at least five times their width, or with a clean cut under a neighbor. A seal that goes from narrow to wide within one bend looks crashed in.
- **Where a seal crosses the edge of another panel,** that edge ends under the rubber, and the sheet metal takes up the difference in height. The seal keeps its section and runs straight on.
- **Model apart what is made apart.** An off-road tire is a plain ring with a clean sidewall, easy to unwrap, plus a separate tread: one segment with bevel weights, repeated around it.

## Look before you show it

Go close, go around, and look along the surface almost flat. The faults sit in corners, at ends and on the side nobody has looked at. A matcap in Workbench shows them better than a path-traced render, in a second per picture.

1. Cage lines on the finished surface. Calm rows, square corners, lines that run on into the next part.
2. Zebra stripes, then a glossy paint matcap. Every bend in a stripe needs a form behind it.
3. Face orientation.
4. Contact and gaps, in millimeters.
5. The sister part: left and right, front and rear. A fault rarely comes alone.
6. What the fix broke: the neighbors of everything that changed.

Save the cameras you look through, 50 or more for a whole car, and use the same ones after every change. Then somebody who didn't build the part, a person or a fresh agent, can review it, and before and after can be compared. When a number says better and the stripes say worse, the stripes are right.
