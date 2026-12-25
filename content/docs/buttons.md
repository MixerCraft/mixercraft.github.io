---
title: Buttons and gestures
description: Give spare buttons actions, and make one button do several things.
---
The **Buttons** page lists every button that the profile does not use for mute, assign or run.

![The Buttons page](shot:buttons)

## Actions

Select the box beside a button and choose an action.

| Section | Actions |
|---|---|
| **Media and system** | Play / Pause, Stop, Next track, Previous track, System volume up and down, System mute |
| **Output devices**, **Input devices** | Make one device the Windows default, or cycle through several |
| **Soundboard** | [Play a sound](/docs/soundboard/), [record](/docs/recording/), stop all sounds |
| **Other** | Run a file or program, send a key combination |
| **Plugins** | Each running plugin's own actions, in [sub-menus](/docs/plugins/#sub-menus) |

**Test** does the action straight away, without the controller.

A button holds one action from each plugin. To do two things in the same plugin, such as changing scene and starting a recording, give them different [gestures](#gestures).

### Several actions on one button

Press **+ Add another action**. One press does them all, from top to bottom.

### Cycle through devices

Tick the devices to switch between. Each press moves to the next one. With none ticked, it goes through every device.

### Send a key combination

Type it, such as `ctrl+shift+m`, or press **Record**, press the keys, then **Stop**. It is sent to the app in front, like typing on the keyboard.

### Run a file or program

Choose the file with **Browse…**. Text in the **arguments** box is passed to the program.

### A number on a button

Some plugin actions take a number, such as how far to dim a light. Type it in the box beside the action.

## Gestures

A gesture is a way to press a button. Each one has its own list of actions. Press **+ Add gesture** to add one.

![The gestures that can be added to a button](shot:button-gestures)

* **Press once**
* **Press twice**, three times or four times
* **Hold**
* Presses that end in a hold, such as **Press twice and hold**

With only one gesture the button acts the moment you press it. When you add others, **Press once** has to wait briefly to see whether you press again.

Two settings at the top of the page control the timing:

* **A hold counts after** is how long to keep the button down.
* **Presses count together when within** is the longest gap between presses. Make it shorter for a quicker response, or longer if double presses are missed.

A dot beside a gesture means that it has an action. To remove a gesture, remove its actions with the cross.

## Button settings

The cog beside a button chooses when it acts and when its light is on. The choices are the same as for [channel buttons](/docs/channel-settings/#button-tabs).

![The settings of a spare button](shot:button-settings)
