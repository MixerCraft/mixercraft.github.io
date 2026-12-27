---
title: Plugins
short: Plugins
description: Install, switch on and update plugins.
---
A plugin can add faders to the mixer, actions to the Buttons page, and pages of its own.

![The Discord plugin on the Plugins page](shot:plugin-discord)

## Install

* With none installed yet, the **Plugins** page offers **Browse the store** and **Install from a file…**.
* From the [Store](/docs/store/) page: **Store › Plugins**, then **Install**.
* From a file: drop a `.mc` or `.midiMixerPlugin` file on the window, or press **Install…** on the Plugins page.
* From MIDI Mixer: **Settings › General › Import from MIDI Mixer…**

!!! warning "Plugins are programs"
    They run code on your computer. Install the ones you trust. Those in the store are read by a maintainer before they are added.

## Use

Select the plugin and press **Turn on**. It starts again by itself the next time you open MixerCraft. **Turn off** stops it.

The tabs are:

* **Info.** What it does and how to set it up.
* **Settings.** Changes take effect the next time the plugin starts. **Restart plugin now** appears when you change one while it is running.
* **Its own pages**, if it has any, such as **Discord** or **Lights**.
* **Log.** What it has reported. Look here if it does not work. See [A plugin's log](#a-plugins-log).

Its faders are then in the channel list on the [Mixer](/docs/mixer/) page and its actions are on the [Buttons](/docs/buttons/) page, under **Plugins** in both lists.

## A plugin's log

Every plugin has its own, on its **Log** tab, with the date and time (UTC) of each line.

![A plugin's Log tab](shot:plugin-log)

* **Keep a log** turns it off or on.
* **Detail** sets how much goes in: **Errors**, **Warnings**, **Information** (the standard), **Detailed** or **Everything**. A change applies to what happens next.
* Select any of the text with the mouse and press Ctrl and C to copy it, or press **Copy all**.
* **Open log** opens the log file. **Show in folder** finds it for you, ready to attach to a message.
* **Clear** empties it.

The files are in the `Logs` folder. Passwords you have typed into a plugin's settings are blanked out, but look through a log before passing it on: it can name your devices, scenes and lights.

## Sub-menus

Select a plugin in either list to open it. A plugin with a lot to offer sorts it into sub-menus, such as one for each light or scene type.

![The OBS Studio menus on a button](shot:plugin-menu)

* The number beside a menu is how many things are in it. When something inside is chosen, it says so.
* The row with the back arrow goes up a level.
* The search box looks through the menu you are in and everything below it.
* A list that already has a choice opens where that choice is.

## Strips on a plugin's page

Where a plugin's page has levels, such as audio sources or lights, they are strips like those on the Mixer page. Audio strips have a meter, mute and Solo, and the same light along the top. A plugin can leave out the parts that make no sense for one of its channels. Light strips have **Temp**, **Hue** and **Sat** knobs where the light supports them, and a bulb to switch it on and off.

![The OBS Studio plugin's Controls page](shot:plugin-obs)

The line under the name shows the memory and processor it uses and how long it has been running.

Some strips have a small lamp under the name, which lights while that person or source is active. Discord uses it to show who is speaking.

![](/assets/img/view-strips.svg) **Strips only**, at the top right of a group of strips, shrinks the window to just that group, such as the people in your Discord channel. It has the same **Full view**, wrapping and **Keep on top** buttons as the [mixer's](/docs/mixer/#strips-only).

## Delete

Press **Turn off**, then **Delete…**. The button is greyed out while the plugin is on. Deleting removes the plugin and keeps its settings, so they are there if you install it again.

## Update

When a newer version is in the store, MixerCraft offers it at start-up. **Update** installs it, and **Skip** stops asking about that version. **Check for updates** on the Plugins page looks straight away.

## Plugins to try

There are {{plugins}} plugins in the collection. [See them all](/plugins/), or follow the [Discord](/tutorials/control-discord/), [Key Lights](/tutorials/control-key-lights/) and [OBS Studio](/tutorials/control-obs/) tutorials.
