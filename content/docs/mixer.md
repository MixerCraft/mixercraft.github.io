---
title: The mixer
description: What a channel can control, and every part of a channel strip.
---
Each strip on the **Mixer** page is a channel. Channels come from the loaded [profile](/docs/profiles/), one for each fader or knob group on your controller.

![The Mixer page with nine channels](shot:mixer "Amber outline: locked. Red outline: muted.")

## Choose what a channel controls

Select the box at the top of a strip. **Plugins** are at the top of the list, then these sections:

| Section | What is in it |
|---|---|
| **Follow desktop** | **Master volume**, and **Focus**, which is whichever app you are using at that moment |
| **Virtual cables** | Inputs and outputs of virtual audio drivers, if you have any |
| **Apps playing sound** | Every app that has played a sound |
| **Inputs** and **Outputs** | Your microphones, speakers and headphones |
| **Monitor brightness** | Monitors whose brightness can be set from the computer |
| **Not available now** | Things you chose that are not running or not connected |

Select a plugin to see the faders it offers, sorted into [sub-menus](/docs/plugins/#sub-menus) where there are many.

Type in the search box to shorten the list. An app stays on its channel when you close it and works again the next time it plays sound. Choosing a device also makes it the Windows default.

### Several things on one fader

Tick more than one entry. The fader moves them all, and mute mutes them all.

### From the controller

If your profile has **Assign** buttons, bring an app to the front and press the button on an empty channel: the app goes on that channel. Press it on a channel in use to clear it. A **Run** button makes the channel's device the Windows default.

## Parts of a strip

* **Name.** Select it to type your own. Press <kbd>Tab</kbd> in an empty name to accept the suggestion and edit it.
* **Fader.** Drag it, or move the one on your controller.
* **Meters.** The sound level, left and right, with a line that holds the peak.
* **Gain.** Scales the whole range of the fader. At 50 %, the fader at the top gives half volume. Drag or scroll to change it, and double-click to reset it.
* **Speaker.** Mute. While muted the speaker is crossed out and the strip gets a red outline.
* **Padlock.** Locks what the channel controls, so it cannot be changed by accident. The volume still moves.
* **Cog.** [Channel settings](/docs/channel-settings/): curves, lights and how its buttons act.

The colours for assigned, muted and locked channels are yours to choose in **Settings › General › Mixer colours**.

## Monitor brightness

A fader can set the brightness of a desktop monitor. The strip's speaker button turns the screen right down, and puts it back when you press it again.

The monitor must support **DDC/CI**. If it is not listed, look for that setting in the monitor's own menu and switch it on. Docks and adapters sometimes block it, and laptop screens use something else. If you change the brightness with the monitor's own buttons, the fader may not notice until MixerCraft next looks at the monitor.

## Light channels

A channel that controls a light from a plugin, such as [Philips Hue or Key Lights](/plugins/), looks different:

* The slider sets brightness and sits in the middle of the strip. There is no meter or gain.
* **Temp**, **Hue** and **Sat** knobs set the colour. A light has only the knobs it supports.
* The bulb switches the light. It is lit when the light is on, and the strip reads **Off** when it is not.

To turn these from your controller, see [Groups](/docs/profiles/).

## Options at the top

**Pickup (avoid volume jumps)** matters for faders without a motor. If you change a volume with the mouse, the fader on the controller is left in the wrong place. With pickup on, it does nothing until it passes the current volume, then takes over. With pickup off, the volume jumps to the fader. Each channel can [override it](/docs/channel-settings/#response).

**Wrap channels onto rows** shows every channel at once in several rows. With it off there is one row that scrolls sideways.
