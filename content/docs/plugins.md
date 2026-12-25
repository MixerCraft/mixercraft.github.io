---
title: Plugins
short: Plugins
description: Install, switch on and update plugins.
---
A plugin can add faders to the mixer, actions to the Buttons page, and pages of its own.

![The Discord plugin on the Plugins page](shot:plugin-discord)

## Install

* From the [Store](/docs/store/) page: **Store › Plugins**, then **Install**.
* From a file: drop a `.mc` or `.midiMixerPlugin` file on the window, or press **Install…** on the Plugins page.
* From MIDI Mixer: **Settings › General › Import from MIDI Mixer…**

!!! warning "Plugins are programs"
    They run code on your computer. Install the ones you trust. Those in the store are read by a maintainer before they are added.

## Use

Select the plugin and press **Activate**. It starts again by itself the next time you open MixerCraft. **Deactivate** stops it.

The tabs are:

* **Info.** What it does and how to set it up.
* **Settings.** Changes take effect the next time the plugin starts.
* **Its own pages**, if it has any, such as **Discord** or **Lights**.
* **Log.** What it has reported. Look here if it does not work.

Its faders are then in the channel list on the [Mixer](/docs/mixer/) page, under its name, and its actions are on the [Buttons](/docs/buttons/) page.

The line under the name shows the memory and processor it uses and how long it has been running.

## Delete

Press **Deactivate**, then **Delete…**. The button is greyed out while the plugin is active. Deleting removes the plugin and keeps its settings, so they are there if you install it again.

## Update

When a newer version is in the store, MixerCraft offers it at start-up. **Update** installs it, and **Skip** stops asking about that version. **Check for updates** on the Plugins page looks straight away.

## Plugins to try

There are {{plugins}} plugins in the collection. [See them all](/plugins/), or follow the [Discord](/tutorials/control-discord/) and [Key Lights](/tutorials/control-key-lights/) tutorials.
