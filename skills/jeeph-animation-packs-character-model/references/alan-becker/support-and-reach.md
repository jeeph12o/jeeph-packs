# Studio 3D support and reach

## 15 Blender rig techniques

Use the [existing model guide](stick-figures.md) for silhouettes, props, control names and export. These additional checks apply to the 15 local Studio 3D rigs tested in Blender 5.2.1 LTS. The visible support change in [Arm Wrestling, 4.5045 s](https://www.youtube.com/watch?v=Dz3za8cdwqM&t=4s) motivates the test. The control hierarchy and measurements belong to the local models.

### Establish a baseline

Work on a disposable copy or in memory. Record the neutral world positions of evaluated bone heads after updating the view layer. Use `rig.matrix_world @ pose_bone.head` on the evaluated armature. Measure each side separately: `Hip` to `Knee` to `Foot`, and `Chest` to `Elbow` to `Hand`. Use Blender units (BU) for drift and `abs(current_length / neutral_length - 1)` for relative error.

On this cast the paired knees, feet, elbows and hands are children of `Root`. `Chest` follows `Hip` and `Head` follows `Chest`. Recheck the hierarchy and scale after edits or import.

### Planted bend

1. Leave `Root` fixed. Set `Hip.location` to 20%, 40%, 60%, 80% and 100% of local `(0.06, -0.12, 0)`. At each load, reset both knees to neutral first. Record both foot positions and all four segment lengths. A planted foot can conceal a shortened leg.
2. Reposition both knees with the two-segment procedure below. For this diagnostic choose the outward bend. For animation preserve the intended bend side from the previous pose. Check all four lengths and both foot positions again.
3. At full load, set `Root.location.x = 0.10`. The predicted world displacement magnitude is `0.10 × length(M × R × (1,0,0))`, where `M` is the armature's world linear transform and `R` the root bone's rest orientation. King Orange measured 0.119 BU at scale 1.19. The other 14 measured 0.100 BU. Compare a moving prop or platform in its own coordinates.
4. Reset the 13 shared controls. Confirm that evaluated positions return to baseline before the reach test.

### Reach with the hand fixed

Set `Hand.L.location.x = 0.18`, then `Elbow.L.location.x = 0.09`. Compare chest-to-hand distance with the sum of the neutral upper and lower arm lengths. The target exceeded this limit on every tested rig. Elbow placement alone cannot make an unreachable target fit.

For the diagnostic keep the hand fixed, preserve the elbow's world Y depth and move the chest toward the hand in XZ until the projected span is 99% of the sum of the projected radii. Choose the elbow intersection nearest its neutral location. Check the other arm, head, chest attachments and feet after moving the chest. In a shot, redistribute the movement through the torso or take a step if needed.

### Two-segment procedure

Given endpoints A and C, desired joint depth Y and rest lengths a and b:

1. Compute squared projected radii `r² = a² - (A.y - Y)²` and `s² = b² - (C.y - Y)²`. If either is negative, revise the depth or endpoints.
2. In XZ, let `d` be the endpoint distance. For coincident centers or a span outside `abs(r - s) ≤ d ≤ r + s`, revise the pose before solving. At tangency preserve the intended bend direction for the next frame.
3. With unit vector `u` from A to C and perpendicular `v`, compute `p = (r² - s² + d²) / (2d)`. The joint candidates are `A.xz + p u ± sqrt(max(0, r² - p²)) v`. Restore Y. Convert the chosen world position back to armature space before placing the pose bone.
4. Update the view layer. Check lengths, drift, reset and the rendered outline across intervening frames. The test tolerance was `1e-5` BU for position and `1e-5` for relative length error. Set shot-specific tolerances for visible contacts.

### Results for all 15 rigs

Raw leg = shortest untreated segment relative to its neutral length over five loads. Reach = requested span relative to total arm length. Chest shift is the world-space correction in the reach test. Opposite arm = right upper arm after solving the left while leaving the right elbow fixed. Values are rounded.

| Character | Raw leg | Reach | Chest shift (BU) | Opposite arm |
| --- | ---: | ---: | ---: | ---: |
| Agent | 69.3% | 111.0% | 0.0946 | 96.3% |
| Ballista | 65.3% | 113.7% | 0.0986 | 96.2% |
| Blue | 69.4% | 111.0% | 0.0946 | 96.3% |
| Green | 69.4% | 111.0% | 0.0946 | 96.3% |
| Hazard | 67.3% | 103.5% | 0.0368 | 99.1% |
| King Orange | 69.4% | 112.3% | 0.1333 | 100.6% |
| Mitsi | 69.9% | 108.4% | 0.0749 | 92.4% |
| Primal | 74.5% | 103.8% | 0.0494 | 96.6% |
| Purple | 69.4% | 111.0% | 0.0946 | 96.3% |
| Red | 69.4% | 111.0% | 0.0946 | 96.3% |
| The Chosen One | 68.0% | 111.0% | 0.0946 | 96.3% |
| The Dark Lord | 68.0% | 111.0% | 0.0946 | 96.3% |
| The Second Coming | 68.0% | 111.0% | 0.0946 | 96.3% |
| victim | 68.0% | 111.0% | 0.0946 | 96.3% |
| Yellow | 69.4% | 111.0% | 0.0946 | 96.3% |

Across 75 loaded positions, corrected leg length error stayed below `1e-6`. The corrected left arm also stayed below `1e-6` with zero measured hand or foot drift. These are static joint tests. Inspect mesh bends, toe edges, grips, staff bases, wing roots and the opposite arm in playback before accepting a shot.

### Two hands and two feet under load

Use this additional test when a pose requires four held contacts. Compare the sustained fold in [The Chosen One's Return, 02:18](https://www.youtube.com/watch?v=dL8F0B8Hj0o&t=138s) with the shifting stance in [The Box, 09:00](https://www.youtube.com/watch?v=OPo5_EBO5JM&t=540s). Identify the intended holds and releases first. The test below belongs to the local rigs.

1. Mark the hands and feet in their support spaces. For a moving grip, update its world target from the prop at each sample. For a deliberate step, end the hold and set a new plant.
2. Move the pelvis across its planned range. Check all four endpoints and all eight segment lengths against the baseline. Apply the two-segment procedure to both elbows and both knees. Keep the intended bend side continuous. If a target is out of range, revise the support or torso pose.
3. Check the evaluated end geometry where available, then restore the baseline. Inspect the approach, deepest bend, release and intervening silhouettes from the shot camera and a second view.

**Studio 3D example.** In Blender 5.2.1 LTS, the test kept both feet planted and placed each hand at 68% of its arm's projected reach to the side and 18% below the chest. With the hip lowered 16% of standing hip height, nine lateral positions ran from −12% to +12% of that height. Reusing the centered elbows and knees produced maximum segment errors of 18.82% for arms and 18.89% for legs. After solving, the maximum relative error was below `2.81e-7` across 135 poses on 15 rigs. Foot drift and reset error were zero. Maximum hand drift was below `1.34e-7` BU. End vertices were checked on 117 poses. Ballista and Hazard lack the tested `Ends` mesh. These offsets are diagnostic examples. Choose the actual range and contacts for the shot.
