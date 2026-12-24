"""OM3D center_line_check: read-only check for a point or crease on the symmetry line.

Run in Blender (Scripting tab, or through Blender MCP). Prints JSON.
Does not change the mesh. Measures the finished surface, with modifiers
(Mirror, Subdivision Surface) applied, in world space.

Two halves can each look round and still meet at an angle. This compares the
bend across every edge on the center plane with the bend one edge further out.
On a smooth surface they are about the same. On a crease the center one stands out.
"""
import json
import math

import bmesh
import bpy

# World axis the model is mirrored across, and where the center plane sits on it.
AXIS = 'X'
CENTER = 0.0
# A center edge is a crease when it bends more than this many degrees...
CREASE_DEGREES = 8.0
# ...and more than this many times as much as the edges next to it.
CREASE_RATIO = 2.0


def bend(edge):
    """Degrees between the two faces of an edge. None if it doesn't have two."""
    if len(edge.link_faces) != 2 or any(f.normal.length < 1e-9 for f in edge.link_faces):
        return None
    return math.degrees(edge.calc_face_angle(0.0))


def neighbor_bend(edge):
    """Largest bend one edge further out, on either side."""
    found = []
    for face in edge.link_faces:
        if len(face.edges) == 4:
            others = [e for e in face.edges if not set(e.verts) & set(edge.verts)]
        else:
            others = [e for e in face.edges if e is not edge]
        found += [b for b in map(bend, others) if b is not None]
    return max(found) if found else 0.0


def target_objects():
    objs = [o for o in bpy.context.selected_objects if o.type == 'MESH']
    if not objs and bpy.context.active_object and bpy.context.active_object.type == 'MESH':
        objs = [bpy.context.active_object]
    return objs


def report(obj):
    if obj.mode == 'EDIT':
        obj.update_from_editmode()
    evaluated = obj.evaluated_get(bpy.context.evaluated_depsgraph_get())
    bm = bmesh.new()
    try:
        bm.from_mesh(evaluated.to_mesh())
        bm.transform(obj.matrix_world)
        bm.normal_update()
        axis = 'XYZ'.index(AXIS)
        size = max((max(v.co[i] for v in bm.verts) - min(v.co[i] for v in bm.verts) for i in range(3)), default=0.0)
        tolerance = size * 1e-5
        center = [e for e in bm.edges if all(abs(v.co[axis] - CENTER) <= tolerance for v in e.verts)]
        creases = []
        worst = 0.0
        for e in center:
            b = bend(e)
            if b is None:
                continue
            worst = max(worst, b)
            n = neighbor_bend(e)
            if b > CREASE_DEGREES and b > CREASE_RATIO * n:
                mid = (e.verts[0].co + e.verts[1].co) / 2
                creases.append({"bend_degrees": round(b, 1), "next_to_it_degrees": round(n, 1),
                                "at_world": [round(c, 4) for c in mid]})
        creases.sort(key=lambda c: -c["bend_degrees"])
        out = {
            "object": obj.name,
            "center_edges": len(center),
            "open_center_edges": sum(1 for e in center if len(e.link_faces) == 1),
            "worst_bend_degrees": round(worst, 1),
            "crease_edges": len(creases),
            "creases_worst_first": creases[:20],
        }
        if not center:
            out["note"] = f"No edges on the center plane ({AXIS} = {CENTER}), so this could not be measured. "\
                          "Check AXIS and CENTER. On a remeshed or scanned surface, judge it by eye from above."
        return out
    finally:
        bm.free()
        evaluated.to_mesh_clear()


def main():
    objs = target_objects()
    out = {"axis": AXIS, "center": CENTER, "meshes": [report(o) for o in objs]}
    if not objs:
        out["error"] = "Select at least one mesh object."
    print(json.dumps(out, indent=2))
    return out


if __name__ == "__main__":
    main()
