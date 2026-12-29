# Camera, effects and sound cues

Use these examples from the 2026-12-29 sample of [Alan Becker's uploads](https://www.youtube.com/@alanbecker) to plan an original shot. Record the source ID, displayed time, decode dimensions and zero-based frame when measuring. Preview tiles locate scenes. Use adjacent decoded frames for contact timing. Image measurements alone cannot identify the creator's software, lens, camera rig or layer hierarchy.

## 06 Camera position

Write one spatial question for each view. [The Far Lands, 55 s](https://www.youtube.com/watch?v=q_zX1UdJVcM&t=55s) uses converging walls to show distance. [Arm Wrestling, 1.001 s](https://www.youtube.com/watch?v=Dz3za8cdwqM&t=1s) shows full bodies and a table. At 4.004 s the wrists dominate. At 6.006 s onlookers fit again.

Use a view along a route for travel distance, a side view for clearance and a witness view for consequence. Keep a common locator in each view. Omit a cut if the existing view answers the next question clearly.

## 07 Camera movement

Track two background landmarks and one contact through the action. Compare their positions and apparent sizes before attributing movement to a character.

| Observed passage | Decision to test |
| --- | --- |
| [Mercenary Tryouts, 50.050 s](https://www.youtube.com/watch?v=kvy93tvmarE&t=50s): wall and window patches show zero whole-pixel displacement across frames 1200 to 1301 at 1920 × 1080. The view changes at 1302. | Hold the room while the action supplies travel. Subpixel drift remains possible. |
| [Onion Skinning, 19.102 s](https://www.youtube.com/watch?v=DaBu3XrMayI&t=19s): between 458 and 465 the boundary rises from row 184 to 131 and the solid yellow region shrinks from 103 to 31 pixels tall. | Widen and offset the view to reveal a longer chain. |
| [Arm Wrestling, 2.669 s](https://www.youtube.com/watch?v=Dz3za8cdwqM&t=2s): the tabletop's white span grows from 36 pixels at 64 to 64 at 90. It remains 64 through the foot lift at 107 to 111 and measures 28 by 141. | Finish moving in before support changes. Widen after recovery to reveal the witnesses. |

The two portrait measurements use 126 × 224 decodes. At another resolution compare normalized sizes. In Blender try a fixed view first, then animate one projection control. Plot landmark width, floor row and hand position. If a framing change hides the contact, finish that change earlier.

**Check what moved.** In [Animator vs. Animation 2, 02:09](https://www.youtube.com/watch?v=WDIeS7NHTpU&t=128s), the chat panel swings across the desktop. At frame 3093 the mean gray level changes by only 0.30 while the mean absolute pixel difference is 46.48 on a 0 to 255 scale at 165 × 120. Follow the title bar and an outside icon before and after the turn. A large difference can come from a moving panel, a foreground obstruction, an effect or a change of view. Inspect the neighboring poses before calling a cut or placing a cue.

## 08 Editing and story beats

[Arm Wrestling, 18.894 s](https://www.youtube.com/watch?v=Dz3za8cdwqM&t=18s): frame 452 shows a table, 453 a flower on a canvas. The canvas is still present at 677. The group at the table returns at [678, 28.278 s](https://www.youtube.com/watch?v=Dz3za8cdwqM&t=28s). The boundary starts are 225 frames or 9.384375 s apart. The intervening edit count is unspecified.

Write what the viewer knows before the cut, the fact the insert supplies and the landmark that locates the return. Remove the insert for one pass. Keep it when the return gains meaning and the viewer can recover the location on the first frame back.

**Keep the hand's owner clear across a cut.** In [The Box, 08:59](https://www.youtube.com/watch?v=OPo5_EBO5JM&t=539s) the line exits right in close view. At frame 12942 the wider view reveals both ends and the resisting body's footing. In [Victim, 12:14](https://www.youtube.com/watch?v=2eHozBXlEpw&t=734s) the tighter view at 17605 keeps the pale head left of the open ring. Match the side of the grip or the order of the heads. Flip the last and first pictures at the cut. Check that the viewer can still assign the hand to the right shoulder.

## 09 Power rules

[App Staff, 62 s](https://www.youtube.com/watch?v=PCV5P6jzLcU&t=62s) places an icon beside a tool. At 106 s the tool points toward a shield shape. [Lucky Block Staff, 120 s](https://www.youtube.com/watch?v=vlVUVsx6BYY&t=120s) shows a trail from a visible origin across the frame. These samples establish visual relationships. Costs and cooldowns remain unknown.

For a new ability specify the input, range, target and persistent change. Show one success, one failure beyond the limit and a solution consistent with it. Pause before the last attempt. Check whether the target and limit can be predicted in grayscale. Add a path or distinct silhouette if a color cue carries the whole rule.

## 10 Visual effects

In [Mercenary Tryouts, 90.090 s](https://www.youtube.com/watch?v=kvy93tvmarE&t=90s) the cyan path is on the left. At frames 2161 to 2164 the right region contains 75,020, 44,337, 17,616 and 784 cyan pixels. At 1920 × 1080 the test uses X ≥ 1000, B > 210, G > 180 and B − R > 60. The count covers both trail and fragments. It measures image area.

Build the moving tip and target first. Add a directional trace, a contact mark and sparse residue in separate passes. Toggle each layer. Keep the incoming direction and changed support readable. Shorten residue that reads like a second strike. Test a steady, localized contrast change for a reduced-flash version. Brightness counts alone cannot certify flash safety.

**Plan what the effect reveals.** Mark the last readable incoming pose, the interval of obscured action and the first readable result. In [The Showdown, 11:22](https://www.youtube.com/watch?v=0a1r0JaONS4&t=682s) white water spreads before the green bursts. The red cluster is briefly clear at frame 16387. In [The Machine, 16:32](https://www.youtube.com/watch?v=l6WeJ9JqDfU&t=992s) the helmet grip gives way to jagged edges. The red outline is clear by 23814, before the green chamber at 23815. Check the restored silhouette at delivery speed. Try a steady local rim that changes width if rapid reversals obscure the result.

## 11 Desktop physics

[Victim, 19.811 s](https://www.youtube.com/watch?v=2eHozBXlEpw&t=19s): an upright selection narrows at frame 475. At 479 the boundary tilts around a curled figure. [At 22.439 s](https://www.youtube.com/watch?v=2eHozBXlEpw&t=22s) the enlarged head and boundary share an angle.

Mark the desktop origin, window corner, selected pivot and pointer tip. Transform only the intended layer. Specify clipping at the window edge and what takes over on release. During the drag, check the tip against its handle and the window against the desktop. A fixed desktop should stay still when the selected content turns.

**Separate reading, pointing and confirmation.** In [Hacker, 09:59](https://www.youtube.com/watch?v=kXtvcYDR1us&t=599s) the field is clear at frame 14383. The large pointer enters at 14407 and overlaps the bright button at 14408. The first two marks are 1.001 seconds apart in this upload. In a new shot, test the label at delivery size, aim the tip on the panel plane and verify the resulting state before marking a successful command.

## 12 Minecraft interactions

[Hydraulic Press, 3.754 s](https://www.youtube.com/watch?v=YMLC8iudXWI&t=3s) shows a yielding cake, then separated pieces at 6.215 s. A gray block at 7.508 s becomes a mound by 10.010 s. A chest at 15.265 s gives way to items by 18.560 s. This is evidence of visual staging. Verify any gameplay rule separately.

For a block interaction, mark aim, reach, first contact, changed cell and consequence. Choose a rigid swap, deformation or emitted item. Step through contact with a grid overlay. Check the tool tip, occupied cell, supporting face and inventory. Each transferred item should have a single location unless duplication is the stated rule.

## 13 Sound effects from picture

All seven local decodes in this study have video only. The 19 markers below are displayed picture times from six of them. Treat every proposed sound as an audition for new work. Leave source onset, peak, loudness and listening notes empty until a suitable recording is available.

| Picture source | Markers in seconds | Audition against silence |
| --- | --- | --- |
| [Mercenary Tryouts](https://www.youtube.com/watch?v=kvy93tvmarE&t=90s) | 90.090, 90.132, 90.466, 90.841 | Compare a lead-in and three visible accents. Prioritize the change of direction. |
| [King Orange's Speedrun](https://www.youtube.com/watch?v=ed6CVvaXZ0I&t=6s) | 6.631625, 6.756750 | Test a reduction in ambience through isolation, then a new room perspective. |
| [Onion Skinning](https://www.youtube.com/watch?v=DaBu3XrMayI&t=19s) | 19.144125 | Check whether the framing change needs a cue at all. |
| [Hydraulic Press](https://www.youtube.com/watch?v=YMLC8iudXWI&t=3s) | 3.753750, 4.921583, 6.214542 | Separate touch, sustained load and break. |
| [Arm Wrestling](https://www.youtube.com/watch?v=Dz3za8cdwqM&t=4s) | 4.462792, 4.504500, 4.671333, 18.893875, 28.278250 | Test load, maximum lift and a confirmed return to support. Compare ambience at the two cuts. |
| [Sticktron](https://www.youtube.com/watch?v=r9YcPibYYc4&t=15s) | 15.056708, 16.683333, 18.393375, 19.811458 | Test related joining sounds with room for the next accent. |

For the foot, frame 111 already shows the return at 4.629625 s. Frame 112 is the later confirmation used in the cue sheet. Spot a dedicated plant against the actual contact in the shot being mixed.

### Sound proposals from the 14 episodes

The separate episode study has 30 picture markers. Its tracks are silent. For a line under tension, try carrying the strain through the cut and adding a scuff on a visible replant. For a dialog, end the writing texture as the text clears and audition confirmation at the verified result. For an embrace, compare a soft late step with silence under the hold. These are ideas for new work. Keep source onset, peak and listening fields empty. The earlier water recording below covers 14.2 to 18 seconds of episode 8 only. It supplies no timing for the burst at 11:22.

### Separate overlapping effects

Mark the physical change first. For a water entry, distinguish the first fresh jet from the surrounding wash and the later return above water. Keep a continuous bed when entries overlap. Test one short accent at a time. For a fight, separate the approach, the change of direction and the recovery. Mute each layer and retain it only if it clarifies a specific action.

In the [local water example at 14.431 s](https://www.youtube.com/watch?v=0a1r0JaONS4&t=14s), the first two sprays are only five frames apart. At the second marker, the strongest 20 ms of the full mix is 13 ms early while the strongest 20 ms above 4 kHz is 116 ms late. The upper-band measure uses a Hann window. The previous wash continues through this interval. Treat both values as clues for listening. Neither identifies an isolated onset.

### Check the baseline before raising an impact

Three live meter passes of [Mercenary Tryouts, 1:28 to 1:33](https://www.youtube.com/watch?v=kvy93tvmarE&t=88s) gave these median changes in the combined YouTube mix. Compare the 100 ms after window `[+60, +160)` with the near window `[−40, +60)` and the earlier window `[−140, −40)` ms relative to each visible flare.

| Picture marker | All bands, after minus near | 4 kHz up, after minus near | 4 kHz up, after minus earlier |
| --- | ---: | ---: | ---: |
| Rising arc, 90.132 s | +1.77 dB | +6.87 dB | +13.99 dB |
| Airborne flash, 90.466 s | +0.45 dB | +11.23 dB | +4.72 dB |
| Downward arc, 90.841 s | +0.96 dB | +9.41 dB | +0.44 dB |

The last upper-band change mostly recovers from a dip. In a new edit, test a shorter previous tail or less competing sound before boosting the hit. These relative meter readings include all sound in the player. The silent-output passes used a 48 kHz browser analyser with 1,024 samples and smoothing off. Player timing, buffering and the analysis window prevent sample-accurate sync conclusions. Use the numbers for comparison only.

## 14 Synchronization and mixing

1. Use an authorized local recording with audio and a known picture alignment. Preserve its original start time. Log picture time, first defensible audible onset, largest absolute sample and strongest 20 ms energy window separately. Calculate `offset_ms = 1000 × (audio_time - picture_time)` on the same clock. Positive means later.
2. For the [supplemental water reference](https://www.youtube.com/watch?v=0a1r0JaONS4&t=14s), the local 48 kHz stereo WAV spans 14.404 to 18.000 s. For each marker search from 25 ms before through 175 ms after, excluding the upper endpoint. Average squared samples across both channels over 960 sample frames, hop by 48, and report the winning window's center. Keep the peak and onset distinct.
3. The five spray crest offsets were +105, −13, +107, +97 and +107 ms. At 14.639625 s the second result changes to +120 ms in the earlier post-marker search. Flag that attribution as ambiguous. This recording falls outside the 100 and supplies no general sync offset.
4. Vary the window width and search boundaries. For the second resurfacing at 16.558208 s, the 20 ms crest moves from −15 ms to +190 ms when the range changes from `[−25, +175)` to `[0, +200)` ms. Both land at search edges. Keep the original timing pending review.

### Place the file on the picture clock

Use zero-based frames and the exact rate. At 48 kHz and 24000/1001 fps one frame spans 2,002 stereo sample frames. Set `start_sample = round(target_frame × 48000 / target_fps) − anchor_in_wav`. For variable frame rates use the displayed time instead of dividing by a nominal rate. Preserve the audio track's time origin.

- Water frame 346 maps to sample 692692. The 14.200 s context file has anchor 11092; the 14.404 s file has anchor 1300. Using the wrong anchor shifts the event by 204 ms.
- The three combat picture markers are 0, 334 and 709 ms from the first flash. For a new 24 fps drill they round to frames 0, 8 and 17. Convert each absolute offset once. At source frame 2161, assuming 24 instead of 24000/1001 introduces about 90 ms of drift.

### Check overlap, fades and level

1. Compare adjoining raw cuts at their original positions. The five water entries share 119, 27, 8 and 24 ms at consecutive joins. Identical, in-phase samples double at unity gain (+6.02 dB). The test sum reached +4.25 dBFS before clipping. Keep the continuous take or blend identical overlaps with complementary weights `1 − t` and `t`. That repair reproduced all 88,560 stereo sample frames in the entry segment at 24-bit precision. Check phase and level again for different takes or moved material.
2. Inspect the fade at the anchor. The second individual splash begins 14.625 ms before its picture marker and uses a 125 ms fade-in. The edited 10 ms centered RMS was 29.23 dB below the raw cut despite unity file gain. Check pre-roll and fade placement before shifting a quiet attack. The raw sequence ends with energy still present; its edited fade supplies the ending.
3. Match comparison copies with constant gain over the same interval. Remeasure integrated loudness and true peak. The two 3.596 s test copies measured −20.00 and −19.99 LUFS. These are test levels. Use the delivery spec for the final mix. Check in context, in mono and at low volume for masking, double hits and cut tails.

The study verified measurements and muted player operation. Leave individual combat onsets, power-effect timing, perceived sync and mix judgments open until an appropriate recording and listening check support them.
