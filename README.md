# MidiMerger
Merge all of your MIDI's in one file

## How to use the script
Using the script is very simple and it just requires 2 steps
1. Set Up the __midi.json__ file following this structure 

    ```js
    {
        "file": "example.mid",
        "program": 30,
        "channel": 0
    },
    ```

    where program and channel can be standard MIDI values and file is your midi file

2. run the script in the terminal without the need of arguments and a brand new MIDI will be created in te same folder as the script

## Requirements
The only requirement is already inside requirements.txt and it's mido install that with python and you're good to go

## License
The license is a standard and basic MIT license that you can find [here](LICENSE)