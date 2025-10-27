import os
import datetime
import shutil
from glob import glob

file_paths = glob('memo/*.txt')

for file_path in file_paths:
    stat = os.stat(file_path)
    created_time = stat.st_birthtime

    created_time = datetime.datetime.fromtimestamp(created_time)

    year = created_time.year
    month = created_time.month
    day = created_time.day

    file_name = os.path.split(file_path)[1]
    new_file_name = f'{year}年{month}月{day}日_{file_name}'
    os.rename(file_path, f'memo/{new_file_name}')

    new_dir = f'interview/{year}年/{month}月'
    if not os.path.exists(new_dir):
        os.makedirs(new_dir)

    dest = f'interview/{year}年/{month}月/{new_file_name}'
    shutil.copy(f'memo/{new_file_name}', dest)
