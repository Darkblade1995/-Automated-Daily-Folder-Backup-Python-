import os
import shutil
import datetime
import schedule
import time

source_dir = r"C:\Users\Fernando Agamez\Desktop\fodlerprueba"
destination_dir = r"C:\Users\Fernando Agamez\Desktop\destinyfolder"

def copy_folder_to_directory(source, dest):
    today = datetime.date.today()
    dest_dir = os.path.join(dest, str(today))


    try:
        shutil.copytree(source, dest_dir)
        print(f"Folder copied to: {dest_dir}")
    except FileExistsError:
         print(f"Folder already exists in: {dest_dir}")   

schedule.every().day.at("18:57").do(lambda: copy_folder_to_directory(source_dir, destination_dir))

print("service running... Press Ctrl+C to stop.")

while True:
    schedule.run_pending()
    time.sleep(60)





