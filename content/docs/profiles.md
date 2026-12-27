---
title: Profiles
description: Load, view, edit, copy and share the description of a controller.
---
A profile tells MixerCraft what is on your controller and which controls belong together.

## View and load

Select a profile to view and edit it. That does not load it: your controller keeps using the loaded one until you press **Load**. The lamp then turns green.

A gold **Preset** lamp marks a profile that came with MixerCraft or its store. Presets can be edited like any other.

The list has these buttons:

* **+** makes an empty profile.
* **Import…** reads a `.json` profile, from MixerCraft or MIDI Mixer. Dropping the file on the window does the same.
* **Browse the profile store** opens the [Store](/docs/store/).

Above a profile are **Copy**, **Export…** and **Delete…**. A deleted preset stays deleted; get it back from the store.

**Input** and **Output** are the MIDI ports. **Auto** finds them by the controller's name. Choose one yourself if you have two of the same controller, or if the lights need a different port.

## Assign

What each channel controls, as a list. It is the same choice as on the [Mixer](/docs/mixer/) page.

## Groups

![The Groups tab, joining controls to a channel](shot:profile-groups)

A group is a channel. It joins controls to jobs:

| Job | Controls | Lights |
|---|---|---|
| **Volume** | The fader or knob | Motor fader, ring or LED bar |
| **Gain** | A second fader or knob for the channel's gain | None |
| **Temperature**, **Hue**, **Saturation** | A fader or knob for that part of a light | None |
| **Peak meter** | None | Lights that show the sound level |
| **Mute** | The button that mutes | Its light |
| **Assign** | The button that assigns the app in front, or clears the channel | Its light |
| **Make default** | A button that makes the channel's speaker or microphone the one Windows uses. On an app channel it does nothing | Its light: the device is the default |

**Volume** is the fader. On a controller with a knob above each fader, put the knob on **Gain**. If the same channel is used for a light, list that knob under **Temperature** as well: MixerCraft uses whichever job suits what the channel controls.

A button marked **(auto)** in the lights list lights itself. Buttons that are in no group appear on the [Buttons](/docs/buttons/) page.

## Controls

![The Controls tab, showing a knob's MIDI address](shot:profile-controls)

Each thing on the controller is a **Fader** (sliders and knobs), a **Button** or a **Light** (a light or display with no control of its own).

Press **Detect the whole control**, then move the control. MixerCraft fills in its channel, command and number.

| Setting | For |
|---|---|
| **Endless knob** | Knobs that turn without end. **Value when turned left** and **right** are what one click sends, and **Clicks from bottom to top** is how many cover the full range |
| **Minimum** and **Maximum** | The lowest and highest values a fader sends |
| **Value when pressed** | What a button sends when pressed |
| **The button has its own light** | The button lights its own LED. The values are what turns it off and on |

Not sure what a control sends? **Settings › Troubleshooting** shows every message. See [Teach MixerCraft your controller](/tutorials/teach-a-controller/).

## Lights

![The Lights tab of a profile](shot:profile-lights)

This sets what **Profile default** means everywhere in this profile: what rings and meters show, and when mute, assign, run and other buttons are lit. Change it here once instead of on every channel.

## Files

Profiles are kept in the `Profiles` folder in MIDI Mixer's format, so an exported profile opens there too. Curves, lights and button actions are kept with your settings instead, so they are not in the exported file.
