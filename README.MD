# Time Zone Converter

A command-line Python program that converts a date and time from a selected time zone to Iran time.

## Features

- Convert a date and time to Iran local time.
- Accept several common time-zone abbreviations.
- Apply daylight saving time rules using the selected time-zone region.
- Detect local times that do not exist or occur twice during daylight saving transitions.
- Validate date, time, and time-zone input.
- Perform multiple conversions in one session.

## Requirements

- Python 3.9 or newer
- `tzdata` on Windows systems where the time-zone database is not available

Install the time-zone database on Windows if needed:

```bash
pip install tzdata
```

## Run

```bash
git clone https://github.com/aliahmadi002/time-zone-converter.git
cd time-zone-converter
python date.py
```

Enter the date, time, and time-zone abbreviation when prompted. The program displays the corresponding time in Iran.

## Supported Time Zones

| Abbreviation | Region used by the app |
| --- | --- |
| UTC / GMT | UTC |
| EST / EDT | America/New_York |
| CST / CDT | America/Chicago |
| MST / MDT | America/Denver |
| PST / PDT | America/Los_Angeles |
| BST | Europe/London |
| CET / CEST | Europe/Paris |
| JST | Asia/Tokyo |
| GST | Asia/Dubai |
| IRST | Asia/Tehran |

Some abbreviations can refer to different regions in other contexts. This app uses the region shown in the table.

## Author

[aliahmadi002](https://github.com/aliahmadi002)
