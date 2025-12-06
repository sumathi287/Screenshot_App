import ctypes
from datetime import date, timedelta
import os
import pyautogui
import sys
from datetime import datetime
import logging
import configparser
import pytz

india_timezone = pytz.timezone("Asia/Kolkata")
if getattr(sys, "frozen", False):
    file_dir = os.path.dirname(sys.executable)
else:
    file_dir = os.path.dirname(os.path.abspath(__file__))
log_file_path = os.path.join(file_dir, "screenshot_log.log")

screenshot_records = os.path.join(file_dir, "screenshot_records")

os.makedirs(screenshot_records, exist_ok=True)


logging.basicConfig(
    filename=log_file_path,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True,
)
logging.info("Screenshot program initialized")
config = configparser.ConfigParser()
file_read_path = os.path.join(file_dir, "config.ini")
if not os.path.isfile(file_read_path):
    logging.error("Program terminated: Required file 'config.ini' not found.")
    sys.exit(1)
file_read = config.read(file_read_path)

level_str_age_of_image = config.get("logging", "age_of_image", fallback="-1")

level_str_age_of_image = int(level_str_age_of_image)

level_str_Delete_of_images = config.get(
    "logging", "Delete_of_images", fallback="NO"
).upper()

level_str_image_extension_type = config.get(
    "logging", "image_extension_type", fallback=".jpg"
).lower()

level_str_image_type_to_delete = config.get(
    "logging", "image_type_to_delete", fallback=".jpg"
).lower()


def date_calculation(image_dir, image_name):
    """
       Calculate the number of days between two date objects
       Delete the image object (specfic extention:selected by user)if the calculated days is match with user input
    Args:
        image_dir(str): here i use the absolute path to access the folder path for image to deleting process
        image_name(str):(.JPEG, .PNG, .GIF, .TIFF, .WebP, .SVG, .BMP, and .HEIF)

    Returns:
        None
    """
    current_date = datetime.now(india_timezone)
    timestamp_from_saved_path = os.path.getctime(image_dir)
    date_from_saved_path = datetime.fromtimestamp(timestamp_from_saved_path)
    date_from_saved_path = india_timezone.localize(date_from_saved_path)
    age_of_image_calculated = (current_date - date_from_saved_path).days
    if age_of_image_calculated == level_str_age_of_image:
        if level_str_Delete_of_images == "YES":
            os.remove(image_dir)
            logging.info(f"deleted: {image_name}")


folder_list = os.listdir(screenshot_records)
for i in folder_list:
    if i.endswith(level_str_image_type_to_delete):
        image_path_var = os.path.join(screenshot_records, i)
        date_calculation(image_path_var, i)
screenshot = pyautogui.screenshot()
logging.info("screenshot captured")
screenshot.show()
time_stamp = datetime.now(india_timezone)
formating_str = time_stamp.strftime("%d-%m-%Y-%H_%M_%S")
file_saved_path = os.path.join(
    screenshot_records, f"image_{formating_str}{level_str_image_extension_type}"
)
logging.info(f"saved as: image_{formating_str}{level_str_image_extension_type}")
screenshot.save(file_saved_path)
logging.info(f"file saved to: {screenshot_records}")
logging.info(f"Program end....")
