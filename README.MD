
# Time Zone Converter

A command-line application built with Python that converts date and time from different time zones to Iran Standard Time.

## Features

- Convert time zones to Iran local time.
- Support multiple time zone abbreviations.
- Automatic Daylight Saving Time (DST) handling.
- Detect nonexistent local times.
- Detect ambiguous times during DST transitions.
- Allow users to choose between duplicated times.
- Validate date, time, and time zone inputs.
- Support multiple conversions in one session.

## Supported Time Zones

| Abbreviation | Time Zone |
|---|---|
| UTC | Coordinated Universal Time |
| GMT | Greenwich Mean Time |
| EST / EDT | America/New_York |
| CST / CDT | America/Chicago |
| MST / MDT | America/Denver |
| PST / PDT | America/Los_Angeles |
| BST | Europe/London |
| CET / CEST | Europe/Paris |
| JST | Asia/Tokyo |
| GST | Asia/Dubai |
| IRST | Asia/Tehran |

**Note:** Some abbreviations are ambiguous internationally. In this project, they map to the regions listed above. Daylight Saving Time is handled according to the selected region, not the abbreviation itself.

## Technologies Used

- Python 3.9+
- datetime
- zoneinfo

## Requirements

Python 3.9 or newer is required.

On Windows, install the time zone database:

```bash
pip install tzdata
```

## How to Run

1. Clone the repository:

   ```bash
   git clone https://github.com/YOUR-USERNAME/time-zone-converter.git
   ```

2. Navigate to the project directory:

   ```bash
   cd time-zone-converter
   ```

3. Run the application:

   ```bash
   python main.py
   ```

4. Enter the date, time, and time zone abbreviation.

5. View the converted Iran local time.

## Project Structure

```text
time-zone-converter/
│
├── main.py
├── .gitignore
└── README.md
```

## License

This project is open-source and available for educational purposes.

## author 

-[aliahmdai](https://github.com/aliahmadi002)