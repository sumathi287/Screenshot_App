# Screenshot

A small Python tool that takes a desktop screenshot, saves it to a folder, and can remove old images based on simple rules.

## Quick summary
- Captures your screen and saves images to the `screenshot_records` folder.
- Can automatically delete old images if enabled in the configuration.
- Logs actions to `screenshot_log.log`.

## Requirements
- Python 3.8 or newer
- pyautogui
- pytz

Install:
```sh
pip install pyautogui pytz
```

## How to run
From the project folder run:
```sh
python screenshot.py
```
If packaged with PyInstaller the program detects that and uses the correct paths.

## Configuration (config.ini)
Open config.ini and edit these keys:
- age_of_image — number of days after which files are eligible for deletion (integer).
- Delete_of_images — "yes" to turn on deletion, "no" to turn it off.
- image_extension_type — extension used when creating new screenshots (e.g. `.png`).
- image_type_to_delete — extension to look for when deleting old files (e.g. `.gif`).

## Where files go
- New screenshots -> screenshot_records/
- Log file -> screenshot_log.log

## Deletion behavior (simple)
- If deletion is enabled, the script checks files in the screenshot folder.
- It compares each file's timestamp to the current time (India timezone is used).
- Files older than `age_of_image` days and matching `image_type_to_delete` are removed.

## Troubleshooting
- If config.ini is missing the script exits and writes an error to the log.
- Timestamps depend on your operating system’s filesystem; results may vary slightly by platform.

## License
MIT