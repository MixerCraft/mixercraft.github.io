---
title: The main window
description: The six pages of MixerCraft and what the status lights mean.
---
![The MixerCraft window with the Mixer page open](shot:mixer)

## Pages

| Page | What it is for |
|---|---|
| [Mixer](/docs/mixer/) | The channels: what each fader controls, its volume, gain, mute, solo and lock |
| [Buttons](/docs/buttons/) | Actions for buttons that no channel uses |
| [Plugins](/docs/plugins/) | Installed plugins, their settings and their own pages |
| [Profiles](/docs/profiles/) | The controllers MixerCraft knows, and how each is laid out |
| [Store](/docs/store/) | More profiles and plugins to download |
| [Settings](/docs/settings/) | Everything else, with logs and troubleshooting |

The back and forward buttons on a mouse move between the pages you have visited. So do <kbd>Alt</kbd> + <kbd>Left</kbd> and <kbd>Alt</kbd> + <kbd>Right</kbd>.

## The MIDI light

| Light | Meaning |
|---|---|
| Green, **MIDI** | The controller is connected |
| Amber, **no MIDI** | The controller was not found, or none is chosen |
| Grey, **MIDI off** | No controller was found and you chose **Use without MIDI** |
| Red, **MIDI error** | The controller was found but could not be opened, usually because another program has it |

The light glows as messages arrive.

## The bar at the bottom

On the left it shows the loaded profile, the MIDI input, the audio system, how many apps have sound and the last MIDI message. The version of MixerCraft is on the right.

## About

Select the version number to see the version and release date, with links to report a problem, to this website and to our [Discord]({{discord}}). Close it with the cross, or by clicking outside it.

![The About panel](shot:about)

## The tray

With one of the tray options on, closing or minimising the window hides it in the system tray, where MixerCraft keeps working. Right-click the tray icon for **Open**, **Restart** and **Quit**.
