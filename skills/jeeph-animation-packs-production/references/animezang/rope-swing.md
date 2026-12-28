# Rope swing: removable guides

Use [Direction's timing map](../../../jeeph-animation-packs-direction/references/animezang/rope-swing.md) for the source and observed poses. A guide is a visual aid for the animation. The exact suspension path is unknown.

1. Frame a complete orbit with room above the raised shoes and below the inverted head. Check the near pass at its largest apparent size. Separate camera motion from the actor's path before adding any follow.
2. Put the two strands in their own collection. Draw each from an upper reference point through the corresponding held palm to a point near the hip. During release, let that guide run independently to its lower endpoint. Inspect depth from the side when the strands overlap on screen.
3. Evaluate the [contact tests](../../../jeeph-animation-packs-character-model/references/animezang/rope-swing.md) on the turn, grip change and return. The actor drives the guides. Hiding or removing the guide collection must leave the actor's animation intact.
4. Use a guided preview for motion review. For a character-only export, exclude the guide collection from renders, enable film transparency and choose a format with alpha. Decode the result and inspect the empty region and the character silhouette over contrasting colors. Verify duration and frame count against the clean cut.
