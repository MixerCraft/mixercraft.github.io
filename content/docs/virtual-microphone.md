---
title: Virtual microphone
description: Let people in a call or a game hear your microphone and your soundboard together.
---
MixerCraft can send your microphone and your sounds into a virtual audio cable. Your call app then listens to the cable instead of the microphone. Sounds still play on your own speakers or headphones.

You need a cable driver. [VB-CABLE](https://vb-audio.com/Cable/) is free, and donations are welcome.

![The virtual microphone settings](shot:settings-soundboard)

## Set it up

1. Install VB-CABLE and restart the PC if it asks.
2. In MixerCraft, open **Settings › Soundboard** and set **Virtual cable** to **CABLE Input**.
3. Leave **Microphone** on **Default microphone**, or choose yours.
4. In your call app, set the microphone to **CABLE Output**.

The names are the right way round: MixerCraft plays *into* the cable's input, and the call app listens to its output.

## Options

* **Include my microphone.** Switch it off to send only sounds.
* **Microphone level.** Make your voice louder or quieter than the sounds, up to 200 %.
* **Virtual mic**, in the [soundboard editor](/docs/soundboard/), decides whether a sound is sent to the call.

## If something is wrong

* **Sounds are faint or cut off.** Turn off noise suppression in the call app. It takes sounds for noise.
* **Nobody hears you.** Check that the call app uses **CABLE Output**, and that **Include my microphone** is on.
* **A howl or echo.** Make sure that **Microphone** is your real microphone and not the cable.

The [Sounds in a call](/tutorials/sounds-in-a-call/) tutorial goes through it in Discord.
