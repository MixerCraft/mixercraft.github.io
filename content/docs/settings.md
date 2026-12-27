---
title: Settings
description: Every setting, tab by tab.
---
## General

![The General tab](shot:settings)

| Section | What is there |
|---|---|
| **Updates** | Your version, automatic checks, **Check now** and **Check plugins**. See [Updates](/docs/updates/) |
| **Shortcut** | **Add to Start menu**, and **Remove from Start menu** once it is there |
| **Folders** | Where everything is kept, with a button to open each folder. See [Folders and backup](/docs/folders/) |
| **Plugins** | Use a different Node.js, and **Import from MIDI Mixer…** |
| **MIDI controller** | **Use without a MIDI device** hides the warning when no controller is found |
| **Solo** | [What pressing **S** on a second channel does](/docs/mixer/#solo): **Move the solo to it** or **Add it to the solo** |
| **Mixer colours** | **Active Channel**, **Muted channel**, **Locked channel** and **Soloed channel**. Pick a colour, or type a hex code or red, green and blue numbers |
| **Scribble strips** | [Displays above the faders](/docs/scribble-strips/) |
| **Window and tray** | See below |
| **On-screen display** | [The bar that shows the volume](/docs/on-screen-display/) |
| **Appearance** | [Light, dark and themes](/docs/themes/) |

### Window and tray

![Window and tray settings](shot:settings-window)

* **Closing the window hides MixerCraft in the system tray.** Otherwise closing the window quits.
* **Minimising the window hides MixerCraft in the system tray.**
* **Start MixerCraft when Windows starts.**
* **Start minimised.** It waits in the tray if either tray option is on, and on the taskbar if not.

## Soundboard

The [virtual microphone](/docs/virtual-microphone/).

## Logs

![The Logs tab](shot:settings-logs)

* **Activity log.** What MixerCraft is doing: devices found, profiles loaded, plugins started and anything that went wrong. It does not record sound or anything you type. **Information** is the recommended amount.
* **MIDI message log.** Every message to and from the controller. It is off as standard because a moving fader writes a lot.
* **View a log.** Read or clear the activity log, the MIDI log and crash reports.

## Troubleshooting

![The Troubleshooting tab](shot:settings-diagnostics)

The first place to look when a control does nothing. It shows whether the MIDI input and output are connected, what Windows can see, and a live list of the signals your controller sends. Each one says which control it belongs to, or **unmapped** if the profile has nothing at that address.
