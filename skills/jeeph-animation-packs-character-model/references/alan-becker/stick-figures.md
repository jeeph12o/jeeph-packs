# Alan Becker stick figures

Use this reference when working on the Studio 3D cast or adapting its rig. The proportions in depth, the controls and the export procedure are choices made for the Blender study. The visual evidence comes from Alan Becker's published work.

## Check the silhouette

Compare the front view against the relevant shot, then turn the figure 38° and 90°. A hollow ring narrows in profile. Check the opening against a contrasting background so it stays distinct from an opaque white face.

| Source and times | Details to check |
| --- | --- |
| [Core cast](https://www.youtube.com/watch?v=0a1r0JaONS4) 00:19, 06:39, 07:10, 09:25 | Keep the open heads of The Second Coming, The Chosen One and The Dark Lord distinct from the solid heads of Red, Yellow, Green and Blue. Check The Dark Lord's dark wristbands against the red arms. |
| [King Orange and Purple](https://www.youtube.com/watch?v=Sp2nxlrQ89w) 18:38, 19:22, 20:33, 29:23 | Compare King Orange's height with the others at a common scale. Check the crown points, staff, Purple's wings and Red's yellow headband. |
| [victim and Mitsi](https://www.youtube.com/watch?v=2eHozBXlEpw) 07:47, 10:19, 10:42 | Preserve victim's gray open head and Mitsi's white face, low tied hair, tapered limbs and two-tone dress. |
| [Mercenaries](https://www.youtube.com/watch?v=kvy93tvmarE) 00:14, 00:59, 01:25, 01:38, 02:10 to 02:13 | Check Agent's rectangular glasses, Ballista's stepped edges, Hazard's outlined body and floating head, and Primal's spiral and layered brown strokes. |

## Pose and inspect the rig

1. Preserve `Root`, `Hip`, `Spine`, `Chest`, `Head` and the paired `Elbow`, `Hand`, `Knee` and `Foot` controls with `.L` and `.R` suffixes. Move `Hip` down for a crouch and compare the foot targets to their starting positions. Check a reach, a turn, a contact pose and a reset. The reset should restore neutral bounds.
2. For a procedural limb, deform the centerline before generating its round surface. When combining disconnected joint spheres in one mesh, record each sphere's vertex range as it is created. Give that range full weight on its own joint. Check that every edge of each rigid cap joins vertices assigned to the same control. Compare posed vertices to the rest vertices transformed by that bone in the same coordinate space.
3. Put each removable prop in a named subcollection. Weight a held prop to its hand, headwear to `Head` and the wing attachment to `Chest`. Check the hanging arm in front and three-quarter views. If the prop crosses the forearm, rotate its rest geometry about the grip and compensate the hand rotation in saved poses. Verify the grip stays fixed during a reach and the wings meet the torso during a turn.

## Export and verify GLB

Save the neutral native rig first. Convert procedural geometry in a disposable copy. Retain the ordered centerline points and control names before conversion. If evaluated stroke vertices lose their weights, project each vertex onto the nearest segment of its own stroke. Clamp the segment parameter `t` to `[0, 1]`. Assign `1 - t` and `t` to the endpoints, merging identical controls. Keep caps and props rigid.

Reimport each GLB into an empty scene. Check that each mesh has a skin, the expected joints are present, vertex weights sum to one within `0.0001`, material names and mesh counts agree, and neutral world bounds agree within `0.001` Blender units. Move a hand and check the evaluated mesh moves. Inspect extreme bends separately since linear skinning can shear a stroke.

## Evidence from Studio 3D

Blender 5.2.1 LTS reopened all 15 native rigs and reimported all 15 GLBs. The checked rigid caps had zero edges crossing control groups. Maximum neutral bounding-box difference after reimport was below `0.0000005` Blender units. These results cover this cast in Blender. Repeat the checks after editing a rig or changing importers.
