import json
import mido
from mido import MidiFile, MidiTrack, Message

with open("midi.json", "r") as f:
    instruments_to_assign = json.load(f)

final_mid = MidiFile(type=1)

tempo_track = MidiTrack()
final_mid.tracks.append(tempo_track)
tempo_meta_copied = False

for item in instruments_to_assign:
    try:
        single_mid = MidiFile(item['file'])
    except FileNotFoundError:
        print(f"Error: File {item['file']} not found. Skipping.")
        continue

    if not tempo_meta_copied:
        final_mid.ticks_per_beat = single_mid.ticks_per_beat
        for track in single_mid.tracks:
            for msg in track:
                if msg.is_meta and msg.type in ['set_tempo', 'time_signature']:
                    tempo_track.append(msg.copy(time=0))
        tempo_meta_copied = True

    for track in single_mid.tracks:
        has_notes = any(msg.type in ['note_on', 'note_off', 'control_change'] for msg in track)
        if not has_notes:
            continue

        new_track = MidiTrack()
        new_track.append(
            Message('program_change', program=item['program'],
                    channel=item['channel'], time=0)
        )

        first_note = True
        accumulated_time = 0

        for msg in track:
            if msg.is_meta:
                accumulated_time += msg.time
                continue

            msg_copy = msg.copy()

            msg_copy.time = msg.time + accumulated_time
            accumulated_time = 0

            if hasattr(msg_copy, 'channel'):
                msg_copy.channel = item['channel']

            if first_note and msg_copy.type in ['note_on', 'note_off', 'control_change']:
                msg_copy.time = 0
                first_note = False

            new_track.append(msg_copy)

        final_mid.tracks.append(new_track)

final_mid.save('custom_instruments_midi.mid')
print(f"MIDI file generated! ticks_per_beat={final_mid.ticks_per_beat}")