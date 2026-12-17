# HELPS - CWA file check tools

Small scripts for finding damaged data blocks in `.cwa` recordings from Axivity AX3/AX6 sensors.
They only need Python 3 and never modify the input file.

## How it works

A `.cwa` file consists of a 1024-byte header followed by data blocks of 512 bytes each. Every data block starts with the marker `AX` and ends with a 16-bit checksum. The sensor chooses the checksum so that all 256 16-bit words of the block add up to zero (modulo 65536). If the data gets corrupted, the sum will almost certainly no longer be zero.

A block counts as bad if it is incomplete, lacks the `AX` marker or fails the checksum test. Block numbers count 512-byte units from the start of the file. Since the header takes up blocks 0 and 1, the data begins at block 2.

## Scripts

### check_cwa.py

Prints the file size, the number of bad blocks and the numbers of the first 20 bad blocks.
Use it to find out which recording files are corrupted.

    py check_cwa.py recording.cwa

### split_cwa.py

Splits a recording into two new files in the same folder: `<name>_good.cwa` contains the header and all intact blocks, `<name>_bad.bin` contains only the bad blocks.
Existing files are never overwritten: if an output file already exists, the script stops with an error.

    py split_cwa.py recording.cwa

Removing blocks leaves gaps in the recording. Make sure to document this and check that your analysis can handle it.

### lost_times.py

Finds all bad blocks and shows when the missing data was recorded, based on the timestamps of the nearest intact blocks (sensor clock, whole seconds). Consecutive bad blocks are reported as a single gap.
Run it on the original recording, not on the `_good.cwa` file.

    py lost_times.py recording.cwa

## Limitations

Passing the check means that a block is intact, not that its contents are plausible. The scripts also cannot detect blocks that are missing entirely.

## Documentation

- [AX technical documentation](https://github.com/digitalinteraction/openmovement/blob/master/Docs/ax3/ax3-technical.md): file layout and checksum
- [cwa.h](https://github.com/digitalinteraction/openmovement/blob/master/Docs/ax3/cwa.h): field-by-field format definition, including timestamp and checksum
