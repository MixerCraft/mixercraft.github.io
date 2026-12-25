---
title: Questions
description: Short answers to common questions.
---
## Is it free?

Yes. MixerCraft is open source under the [MIT licence](/licence/), for personal and commercial use. If you like it, you can [donate on Ko-fi]({{kofi}}).

## Does it work on Mac or Linux?

No. It controls volumes through Windows' own audio system. It needs 64-bit Windows 10 (version 2004 or later) or Windows 11.

## Will my controller work?

If Windows sees it as a MIDI device, yes. {{controllers}} controllers have a [ready-made profile](/controllers/), and you can [teach MixerCraft](/tutorials/teach-a-controller/) any other.

## Can I use it without a controller?

The on-screen mixer works with a mouse, but it is made for a controller.

## Can I use it at the same time as MIDI Mixer?

Not with the same controller. Windows lets only one program use a controller at a time. Close one before you open the other.

## Do my MIDI Mixer profiles and plugins work?

Yes, with a few exceptions. See [MIDI Mixer compatibility](/docs/compatibility/).

## Does it work with MIDIMaster plugins?

No. It runs MIDI Mixer plugins and its own.

## Can one fader control two apps?

Yes. Tick both in the [channel's list](/docs/mixer/#several-things-on-one-fader).

## Can a fader go above 100 %?

No. Windows app volumes stop at 100 %. A single sound on the [soundboard](/docs/soundboard/) can be made louder.

## Can it save the last minute of sound?

No. [Recording](/docs/recording/) starts when you press the button.

## Why does Windows warn me about it?

The program is not code-signed, so Windows does not know who made it. You can read the [source code]({{app}}), [check your download](/docs/install/#check-the-download), or [build it yourself](/docs/build-from-source/).

## How do I ask for a feature?

[Open an issue on GitHub]({{app}}/issues).
