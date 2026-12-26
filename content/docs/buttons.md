---
title: Buttons and gestures
description: Give spare buttons actions, and make one button do several things.
---
The **Buttons** page lists every button that the profile does not use for mute, assign or run, with what each one does.

![The Buttons page](shot:buttons)

Press **Edit** beside a button to open it. At the top you can give it a name of your own, and the cog opens its [button settings](#button-settings). **‹ All buttons** goes back to the list.

## Steps

What a button does is a list of steps, done from top to bottom.

![A button with four steps: solo, set brightness, wait and switch to window](shot:button-actions)

Press **+ Add step**, pick a kind of step on the left, then what it should do. **Search** looks through every kind at once.

![Choosing what a step does](shot:button-chooser)

| Kind | Steps |
|---|---|
| **Mute** | Mute or unmute an app, a device, the master volume, the app in front, or a plugin's channel |
| **Set volume** | Put any of those at a level you choose |
| **Solo** | Mute the others, so that only one app, device or channel is heard |
| **Media and system** | Play / Pause, Stop, Next track, Previous track, System volume up and down, System mute |
| **Output devices**, **Input devices** | Make one device the Windows default, or cycle through several |
| **Soundboard** | [Play a sound](/docs/soundboard/), [record](/docs/recording/), stop all sounds |
| **Other** | Run a file or program, send a key combination |
| **Plugins** | Each running plugin's own actions, listed under its name |
| **Profiles** | Switch to another profile |
| **Switch to window** | Bring a running program to the front |
| **Wait** | Pause before the next step |

On each step, **Change** picks something else, the arrows move it earlier or later, and the cross removes it. **Test** does that step straight away, and **Test all** runs the whole list, without the controller.

A button holds one step of most kinds, such as one media key, one output device and one action from each plugin. **Mute**, **Set volume**, **Switch to window**, **Wait** and sounds can be used as often as you like. To do two things in the same plugin, such as changing scene and starting a recording, give them different [gestures](#gestures).

### Mute and set volume

A **Mute** step can **Mute / unmute**, only **Mute** or only **Unmute**. A **Set volume** step has a slider for the level. Neither needs a fader, so a spare button can mute your microphone or turn your music down.

**Monitor brightness** is listed with these too: a **Set volume** step on a monitor sets its brightness, and a **Mute** step turns it down or back up.

### Solo

The first press mutes the others of the same kind: other apps for an app, other speakers for a speaker, other microphones for a microphone, or a plugin's other channels in the same group. The next press puts them back, leaving muted anything that was muted before. Virtual cables are never muted. Switching profile or quitting MixerCraft also ends a solo.

### Switch to window

Choose a program from those that have a window open. The button brings it to the front, even if it was minimised. Press again for that program's next window. It does not start a program that is closed: use **Run a file or program** for that.

### Wait

**Pause for** sets how long, up to 60 seconds. For example, mute your music, wait 30 seconds, then unmute it. Pressing the button again starts its list from the top.

On a **While held** sound or a **Hold** gesture, steps still waiting when you let go do not leave anything running: a sound plays through once.

### Switch profile

The button loads the other profile, with that profile's channels and buttons. To come back, give a button in the other profile its own **Profiles** step.

### Cycle through devices

Tick the devices to switch between. Each press moves to the next one. With none ticked, it goes through every device.

### Send a key combination

Type it, such as `ctrl+shift+m`, or press **Record**, press the keys, then **Stop**. It is sent to the app in front, like typing on the keyboard.

### Run a file or program

Choose the file with **Browse…**. Text in the **arguments** box is passed to the program.

### A number on a button

Some plugin actions take a number, such as how far to dim a light. Type it in the box under the step.

## Gestures

A gesture is a way to press a button. Each one has its own list of steps. Press **+ Add gesture** to add one.

![The gestures that can be added to a button](shot:button-gestures)

* **Press once**
* **Press twice**, three times or four times
* **Hold**
* Presses that end in a hold, such as **Press twice and hold**

With only one gesture the button acts the moment you press it. When you add others, **Press once** has to wait briefly to see whether you press again.

Two settings at the top of the page control the timing:

* **A hold counts after** is how long to keep the button down.
* **Presses count together when within** is the longest gap between presses. Make it shorter for a quicker response, or longer if double presses are missed.

A dot beside a gesture means that it has steps. To remove a gesture, select it and press **Remove this gesture**.

## Button settings

The cog beside a button's name chooses when it acts and when its light is on. The choices are the same as for [channel buttons](/docs/channel-settings/#button-tabs).

![The settings of a spare button](shot:button-settings)
