---
title: Channel settings
description: The cog on a channel: fader curves, limits, lights, outputs and how its buttons act.
---
Select the cog on a strip. There is a tab for the fader and one for each button the channel has. Changes apply when you press **Save**.

![The Fader tab of a channel's settings](shot:channel)

**Live** on the right shows the control's address and its value as you move it, so you can try a curve before saving.

## Curve

The curve is how the volume changes as you move the fader.

| Curve | How it feels |
|---|---|
| **Even** | Equal movements make equal changes |
| **Fine when quiet** | Small steps at low volume, faster near the top |
| **Fine when loud** | Rises quickly, then small steps near the top |
| **Gentle ends** | Gentle at both ends, steeper in the middle |
| **Your own** | A shape you draw |

To draw your own, drag a dot to move it, double-click the line to add one and right-click a dot to remove it.

## Behaviour

* **Reverse the fader** makes pushing it up quieter.
* The sliders for the volume at the bottom and at the top of the fader limit the range. Set the top to 60 % and the channel can never go louder than that.
* **Avoid volume jumps** can be **Same as the Mixer page**, or always on or off for this channel.

## Lights, rings and meters

![Light and output settings for a channel](shot:channel-lights)

Choose what the lights your profile already gives this channel show.

| Choice | Shows |
|---|---|
| **Profile default** | What the profile's [Lights tab](/docs/profiles/#lights) says |
| **Volume** | The volume you set |
| **Audio level** | The live sound, like a VU meter |
| **Always on**, **Off** | A steady light, or none |

**Reverse** makes the light full when the level is low.

## More lights

**Show the fader's position somewhere else on the controller** replaces the profile's motor fader or ring for this channel.

**+ Add a light** sends the channel to up to eight more lights or displays. Each can follow the value, react to sound or stay on. Set the address by hand, or press **Detect** and move or press the control it belongs to. **Value when off** and **Value when full** are what is sent at the bottom and the top.

## Button tabs

A monitor channel's button is called **Dim button**, and a light's **On/off button**.

![The Mute button tab of a channel's settings](shot:channel-button)

**Act on** decides when the button does its job:

| Choice | Use it for |
|---|---|
| **Press** | Ordinary push buttons |
| **Release** | Acting as the button comes back up |
| **Every change** | A latching switch, or a button that sends a message both ways |

**Button light** decides when the light is on:

| Choice | The light is on |
|---|---|
| **Profile default** | As the profile's Lights tab says |
| **Disabled** | Never |
| **When assigned** | While the channel has something to control |
| **When on** | While what it controls is on, such as muted |
| **When off** | The opposite |
| **Toggle** | Changes on every press, like a switch |
| **Inverted toggle** | The same, starting lit |
| **While pressed** | Only while you hold the button |
| **Always on** | Always |

**Use a different light on the controller** is for controllers that light a button with a different note or controller number from the one the button sends.

The cog on the [Buttons](/docs/buttons/) page has the same choices.
