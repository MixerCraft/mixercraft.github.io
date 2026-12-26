---
title: Teach MixerCraft your controller
description: Make a profile for any MIDI controller by moving its controls.
need: any controller that Windows sees as a MIDI device.
shot: profile-controls
---
Look in the [list of controllers](/controllers/) first. If yours is there, install its profile and you are done.

## 1. Make an empty profile

Open **Profiles** and press **+** at the top of the list. Type your controller's name at the top.

Set **Input** to your controller. If it has lights or motor faders, set **Output** as well. Press **Load**.

## 2. Add the first fader

Open the **Controls** tab. Press **+** beside **Controls** and choose **Fader**, for sliders and knobs alike. Name it, such as *Fader 1*.

Press **Detect the whole control**, then move that fader. The channel, command and number fill in.

![The Controls tab with a knob selected](shot:profile-controls)

Repeat for each fader and knob.

### Knobs that turn without end

Switch on **Endless knob**. MixerCraft needs to know what one click sends each way:

1. Open **Settings › Troubleshooting** and turn the knob one click to the right. Note the number after `value`.
2. Turn it one click to the left and note that number.
3. Back on the **Controls** tab, type them into **Value when turned right** and **Value when turned left**.

![The live list of messages on the Troubleshooting tab](shot:settings-diagnostics "The number after “value” is what the knob sent. This list counts MIDI channels from 0, and the Controls tab counts them from 1.")

If the volume moves too fast or too slowly, change **Clicks from bottom to top**. More clicks means finer control.

## 3. Add the buttons

Press **+** and choose **Button**, then detect each one the same way.

If the button has a light, switch on **The button has its own light** and try it. Many controllers light a button when they receive the same message that it sends.

## 4. Join them into channels

Open the **Groups** tab. A group is one strip on the mixer.

1. Press **+** beside **Groups** and name the group.
2. In the **Volume** row, choose its fader.
3. In the **Mute** row, choose its button, and in **Lights** the same button marked **(auto)**.

![The Groups tab](shot:profile-groups)

Repeat for each strip. Leave out buttons you want for other things: they appear on the **Buttons** page.

## 5. Try it

Open **Mixer**, give a channel an app and move its fader. If something does not respond, look at **Settings › Troubleshooting**: **unmapped** means that no control has that address.

## 6. Share it

Press **Export…** on the profile and [add it to the library](/docs/share-a-profile/), so that the next owner of your controller has nothing to do.
