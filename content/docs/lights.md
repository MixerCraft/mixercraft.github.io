---
title: Lights and motor faders
description: What the lights, rings, meters and motor faders on your controller show, and where to change it.
---
MixerCraft sends the state of every channel back to the controller. Change a volume with the mouse and a motor fader moves, a ring fills and the mute light follows.

This needs the controller's MIDI **Output**. It is found automatically, or you can choose it above the profile on the [Profiles](/docs/profiles/) page.

## Three places to change them

| Where | Changes |
|---|---|
| **Profiles › Lights** | The standard for the whole profile |
| The cog on a channel | One channel, and its buttons |
| The cog on the Buttons page | One spare button |

A channel or button that says **Profile default** follows the profile. Anything else overrides it.

## What each kind of light does as standard

| Light | Shows |
|---|---|
| Ring, LED bar or motor fader | The volume |
| Meter | The sound level |
| Mute button | Lit while muted |
| Mute button on a [light channel](/docs/mixer/#light-channels) | Lit while the light is on |
| Assign button | Lit while the channel has something assigned |
| Make default button | Lit while the device is the Windows default |
| Other buttons | Lit while the button has an action |

## Make a ring dance to the music

Open the channel's cog. Under **Lights, rings and meters**, set **Volume lights** to **Audio level**. To do it for every channel, make the same change on the profile's **Lights** tab.

## Lights that are not in the profile

Use **+ Add a light** in the [channel settings](/docs/channel-settings/#more-lights), or add a **Light** to the [profile](/docs/profiles/#controls) and choose it in a group.

## Small displays

Controllers with a display above each fader have their own page: [Scribble strips](/docs/scribble-strips/).
