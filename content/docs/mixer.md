---
title: The mixer
description: What a channel can control, and every part of a channel strip.
---
Each strip on the **Mixer** page is a channel. Channels come from the loaded [profile](/docs/profiles/), one for each fader or knob group on your controller.

![The Mixer page with nine channels](shot:mixer "The light along the top shows each channel's state. Amber outline: locked. Red outline: muted.")

## Choose what a channel controls

Select the box at the top of a strip. **Plugins** are at the top of the list, then these sections:

| Section | What is in it |
|---|---|
| **Changes with what you do** | **Master volume**, and **App in use**, which is whichever app you are using |
| **Virtual cables** | Inputs and outputs of virtual audio drivers, if you have any |
| **Apps playing sound** | Every app that has played a sound |
| **Microphones and other inputs**, **Speakers and headphones** | Your devices |
| **Monitor brightness** | Monitors whose brightness can be set from the computer |
| **Not available now** | Things you chose that are not running or not connected |

Select a plugin to see the faders it offers, sorted into [sub-menus](/docs/plugins/#sub-menus) where there are many.

Type in the search box to shorten the list. An app stays on its channel when you close it and works again the next time it plays sound. Choosing a device also makes it the Windows default.

### Several things on one fader

Tick more than one entry. The fader moves them all, and mute mutes them all.

### From the controller

If your profile has **Assign** buttons, bring an app to the front and press the button on an empty channel: the app goes on that channel. Press it on a channel in use to clear it. A **Make default** button makes the channel's speaker or microphone the one Windows uses.

## Parts of a strip

* **Top light.** The channel's state at a glance. See [below](#the-light-along-the-top).
* **Name.** Select it to type your own. Press <kbd>Tab</kbd> in an empty name to accept the suggestion and edit it.
* **Fader.** Drag it, turn the mouse wheel while the pointer is over it, or move the one on your controller.
* **Meters.** The sound level, with a line that holds the peak. There are two, for left and right, or one for a mono source such as a mono microphone.
* **Gain.** How loud the channel is with its fader at the top. At 50 %, the top of the fader gives half volume. Drag or scroll to change it, and double-click to reset it.
* **Speaker.** Mute. While muted the speaker is crossed out and the strip gets a red outline.
* **S.** [Solo](#solo): hear only this channel.
* **Padlock.** Locks what the channel controls, so it cannot be changed by accident. The volume still moves.
* **Cog.** [Channel settings](/docs/channel-settings/): curves, lights and how its buttons act.

### The light along the top

| Light | The channel |
|---|---|
| The **Active Channel** colour | Has something to control, and it is running |
| The **Muted channel** colour | Is muted |
| The **Soloed channel** colour | Is the one being soloed |
| Dark | Has nothing assigned, its app is closed, it is switched off or dimmed, or another channel is soloed |

The colours, and the padlock's, are yours to choose in **Settings › General › Mixer colours**.

![Spotify soloed: its light and S button are lit, and the channels it silenced are dark](shot:mixer-solo)

## Solo

Press **S** to hear only that channel. The others of the same kind are muted: other apps for an app, other speakers for a speaker, other microphones for a microphone. Press **S** again to bring them back, leaving muted anything that was muted before. An app that starts while you are soloing is muted too.

**Settings › General › Solo** chooses what happens when you press **S** on a second channel:

| Choice | Pressing S on a second channel | Pressing a lit S |
|---|---|---|
| **Move the solo to it** (the usual choice) | Only the new one is heard | Puts everything back |
| **Add it to the solo** | It is heard as well | Drops that one. Dropping the last puts everything back |

Apps, microphones, speakers, lights and each plugin's channels are soloed separately, so soloing a person in Discord leaves your apps alone. A spare button can do the same with a [Solo step](/docs/buttons/#solo).

## When an app is closed

The channel keeps its app, and its volume and mute. You can still change them, and they are applied when the app comes back. Your controller goes on showing them too: the ring or motor fader has the level, and the mute light is lit if it is muted.

## Monitor brightness

A fader can set the brightness of a desktop monitor. The strip has no meter or gain. Its screen button dims the monitor as far as it will go, and puts it back when you press it again; the strip then reads **Dimmed**.

The monitor must support **DDC/CI**. If it is not listed, look for that setting in the monitor's own menu and switch it on. Docks and adapters sometimes block it, and laptop screens use something else. If you change the brightness with the monitor's own buttons, the fader may not notice until MixerCraft next looks at the monitor.

## Light channels

A channel that controls a light from a plugin, such as [Philips Hue or Key Lights](/plugins/), looks different:

* The slider sets brightness and sits in the middle of the strip. There is no meter or gain.
* **Temp**, **Hue** and **Sat** knobs set the colour. A light has only the knobs it supports. Drag or scroll one to turn it; its value shows while you do.
* The bulb switches the light. It is lit when the light is on, and the strip reads **Off** when it is not.

To turn these from your controller, see [Groups](/docs/profiles/).

## Make the strips bigger or smaller

Use the slider at the bottom right of the window, or **−** and **+** beside it, to draw the strips anywhere from 50 % to 200 % of their usual size. Click the percentage to go back to 100 %. On a touch screen you can pinch the strips, and with a mouse you can hold <kbd>Ctrl</kbd> and turn the wheel over them.

## Strips only

![](/assets/img/view-strips.svg) **Strips only**, at the top right of the Mixer page, shrinks the window to just the channels. Put it in a corner of the screen, or drag it onto a separate touch screen and use it as your mixer. A MIDI controller is not needed.

![Only the channel strips, with the button back to the full window beside them](shot:mixer-strips)

The window opens just big enough for the strips, at the size you chose with the slider. In one row you can drag it wider or narrower. With wrapping on, it opens in two rows and you can drag it both ways.

The button under **Full view** switches between ![](/assets/img/view-row.svg) one row and ![](/assets/img/view-wrap.svg) wrapped rows, and resizes the window to suit. Its picture shows which you have now.

![](/assets/img/view-pin.svg) **Keep on top**, the last button beside the strips, holds them in front of other windows. It turns blue while pinned; press it again to let other windows cover the strips. The full window is never held on top, and the strips come back pinned or not, as you left them. A game running in exclusive full screen still covers them; choose borderless or windowed in the game if you need both on one screen.

![](/assets/img/view-full.svg) **Full view**, beside the last strip, brings back the menu and the rest of MixerCraft. To change the strip size, go back, change it and choose **Strips only** again, or pinch the strips.

## Options at the top

![](/assets/img/view-smooth.svg) **Avoid volume jumps**, beside the profile name, matters for faders without a motor. If you change a volume with the mouse, the fader on the controller is left in the wrong place. With this on, a fader does nothing until you move it to where the volume already is, then takes over. With it off, the button changes to ![](/assets/img/view-jumps.svg) and the volume jumps to the fader. Each channel can [override it](/docs/channel-settings/#behaviour).

The next button switches between ![](/assets/img/view-row.svg) one row, which scrolls sideways, and ![](/assets/img/view-wrap.svg) **wrapped rows**, which show every channel at once. Its picture shows which you have now.
