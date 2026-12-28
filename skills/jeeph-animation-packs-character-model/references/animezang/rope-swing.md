# Rope swing: grip and inversion tests

Use the [source and timing map](../../../jeeph-animation-packs-direction/references/animezang/rope-swing.md). These are tests for an animated rig. The footage does not establish the hidden attachment or an exact grip.

1. **Support pivot.** Inspect the selected copy. On Jeeph, the body, upper arms, forearms, hands and leg segments are siblings beneath `Jeeph.root`. Carry travel and heading on the root. Solve every sibling from the same pelvis and torso transform. The head follows the body. Scrub a complete turn with one fixed pose and check both shoulders and hips stay connected.
2. **Grip.** Mark the palm contact in hand-local coordinates. Solve the wrist from this offset, then aim the elbow outward with a consistent bend direction. Compare the evaluated palm against its moving target for every held frame. Correct the target or posture if the arm cannot reach. Preserve segment lengths.
3. **Inversion.** Test the seated lean, horizontal back, deep fold and return. Inspect front and side views for knees hitting the face, forearms entering hair, and shoes crossing. Keep quaternion signs continuous across turns. Check adjacent frames for an elbow or wrist flip.
4. **Release and return.** Ease the free hand away from its last grip. Blend to the next reachable target before closing the hand. Measure drift only during the marked holds. Confirm the same pose survives after reopening the working copy and hiding the guides.
