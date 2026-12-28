# Model and rig review

Use this list before handing off a reusable character asset.

## Model

- The intended style and proportions read in front, side, and three-quarter views.
- Major shapes remain recognizable at thumbnail size.
- The neutral pose is balanced and suitable as a repeatable starting point.
- Materials and details support the silhouette and facial expression.
- Scale, origin, collection structure, and object names are understandable.

## Rig

- The global/root control moves the whole character predictably.
- Limb controls have clear names and useful ranges.
- Feet and hands can hold contacts without visible drift in the tested poses.
- Bends and turns preserve the intended volume and do not flip unexpectedly.
- Facial controls can reach the required expression without hiding the eyes or mouth.
- Constraints and dependencies are documented when they are not obvious.
- For a [floppy accessory](floppy-jiggle-rig.md#build-the-bend), test the manual bend and neutral reset. With physics connected, check that each handle follows its own proxy without a snap or double transform. Document the attachment, handles and manual override.
- For fight or action work, test guard, deep evade, lunge, torso turn, impact recoil, fall, and recovery. Check silhouette and planted contacts through each pose. Keep speed lines, smears, afterimages, debris, and impact flashes in Production's effects pass.

## Facial controls

Use Direction's [facial expression acting guide](../../jeeph-animation-packs-direction/references/facial-expression-acting.md) to select the expressions needed for the character and shot. The rig should support the brief's emotion changes with a small set of usable controls; it does not need one preset for every emotion.

- Check brow movement, eyelid openness and squint, gaze, mouth corners, jaw opening, and any cheek or nose deformation used by the design.
- Test neutral, happiness, anger, sadness, fear, surprise, and disgust as posed combinations. Test any brief-specific emotions such as pain, exhaustion, resolve, or a smile through sadness.
- Test intensity and asymmetry, including a strong version, a subtle version, and a mixed pose. Verify useful controls do not collapse the face or obscure the eyes and mouth.
- Step between poses and return to neutral. Check for clipping, gaps, doubled features, abrupt jumps, and unintended left/right symmetry in front and three-quarter views.
- For graphic face variants, align the features and record variant names. For deforming faces, record neutral values, control names, limits, and tested combinations.

Hand off missing controls or simplified expressions so Animation Direction can adapt the performance to the available rig.

## Speech poses

For a speaking character, inspect the existing face and the closest required view. Map the visible speech poses (visemes) to available controls. Use [Kuzillon's mouth drawings](https://youtu.be/6l3mVMqYJ4g?t=56) as a visual reference.

- **Graphic face:** align mouth variants to the same point on the head. Switch one variant at a time. Check for jumps, doubled outlines and gaps during a head turn.
- **Deforming face:** use the existing shape keys or bones for jaw opening, lip seal, rounding and corner spread. Check that a smile can ease out of the lips while the cheeks and eyes stay lifted. Add teeth or tongue detail only where visible.
- **Pose test:** step through rest → sealed lips (M/B/P) → round (Oo) → upper teeth against lower lip (F/V) → open vowel (Ah) → rest. Test both smiling and serious expressions. Check front and three-quarter views for gaps in the seal, clipping and a clean reset.
- **Close-up test:** if needed, compare a brief tongue lift (L) with a tip at the teeth (Th), then teeth showing (D/J) with a forward pucker (Ch). Check the transitions as well as the poses.

Give Animation Direction the control names or variant IDs, neutral values, tested combinations and any simplified or missing poses. Use `jeeph-animation-packs-direction` for timing against a take.

## Handoff

Record the saved file path, Blender version, primary controls, tested poses, known limitations, and any external assets needed to reopen the file.
