---
title: Troubleshooting
description: The usual problems and how to fix them.
---
## The controller does nothing

Look at the dot at the bottom left of the window.

**Red, or a message that the MIDI input couldn't be opened.** Another program is using the controller. Windows lets only one use it at a time.

![A message that the MIDI input couldn't be opened, with a Rescan now button](shot:midi-busy)

Close MIDI Mixer, your music software or any other MIDI program. MixerCraft connects by itself within a couple of seconds, or press **Rescan now**.

**Amber.** The controller was not found. Check the cable, then choose the port yourself with **Input** on the [Profiles](/docs/profiles/) page.

**Green, but nothing moves.** Open **Settings › Troubleshooting** and move a control.

* *Nothing appears.* The controller is not sending. Check its mode and that the right port is chosen.
* *It says **unmapped**.* The profile expects a different address. The controller is probably in another mode; the X-TOUCH MINI, for example, has Standard and Mackie Control modes. Change the mode, or use [Detect](/docs/profiles/#controls) to set the control again.
* *It names a control.* The control works, so check what its channel is assigned to.

## The lights do not work

* Check that **Output** is set above the profile.
* Some controllers light up only in one mode. Try the others.
* Look at **Button light** in the [channel settings](/docs/channel-settings/#button-tabs). It may be **Disabled**.

## An app is not in the list

Apps appear once they have played a sound. Play something in it, then open the list again.

## The volume jumps when I touch a fader

Switch on **Avoid volume jumps** on the Mixer page. See [Options at the top](/docs/mixer/#options-at-the-top).

## The fader moves but the volume does not

With **Avoid volume jumps** on, the fader has to reach the current volume first. Move it through its whole travel once.

## A double press counts as two single ones

Raise **Double presses must be within** on the [Buttons](/docs/buttons/#ways-to-press) page. If a single press feels slow, lower it.

## A plugin does not start

Look at its **Log** tab. For more, set **Detail** to **Detailed** and turn the plugin off and on again. Plugins made for a web page instead of Node.js are [not supported](/docs/compatibility/).

## People in my call hear nothing

See [Virtual microphone](/docs/virtual-microphone/#if-something-is-wrong).

## Couldn't reach GitHub

MixerCraft gets updates and the Store's lists from GitHub. This message means it could not connect. Check that the PC is online and that a firewall or antivirus is not blocking MixerCraft, then press **Check now** or **Refresh** again. Everything you have installed keeps working.

## Windows will not run it

Choose **More info**, then **Run anyway**. See [Install](/docs/install/).

## It will not start, or it closes

1. Read `Logs\MixerCraft-crash.log` in the MixerCraft folder.
2. Start it in safe mode, without audio, MIDI or plugins. In PowerShell, in the MixerCraft folder:

```powershell
$env:MIXERCRAFT_SAFE = 1
.\MixerCraft.exe
```

If it starts that way, one of those three is the cause. Move folders out of `Plugins` one at a time to find a plugin that is at fault.

## Report a problem

Not sure it is a fault? Ask on our [Discord]({{discord}}) first.

[Fill in the problem form on GitHub]({{app}}/issues/new?template=bug_report.yml) and include:

* what you did, what you expected and what happened
* your controller, and your versions of MixerCraft and Windows
* the log file, `Logs\MixerCraft.log`
* for a problem with a plugin, its log too: **Show in folder** on the plugin's **Log** tab finds it

Messages on screen are short. The log has the same message followed by **Details**, which is what is needed to find the cause.

Look through the log before posting it. It has the names of your devices and apps in it.
