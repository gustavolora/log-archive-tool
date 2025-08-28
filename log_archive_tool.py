#!/usr/bin/env python3

# -*- coding: utf-8 -*-

import os
import tarfile
from datetime import datetime
import argparse
from shutil import make_archive

"""
log_archive_tool.py     
This script is used to manage the archiving of log files.
It provides functionality to archive logs based on specified criteria.
"""
BASE_DIR = os.getcwd()
print(BASE_DIR)

def folder_validator(folder_name):
    folder = str(f"{BASE_DIR}/{folder_name}")
    print(folder)
    if os.path.exists(folder):
        if os.path.isdir(folder):
            return True
        else:
            raise NotADirectoryError(f"{folder} it is not a directory")
    else:
        raise Exception(f"Directory {folder_name} does not exist")


def arg_receiver():
    """
    This function is used to receive the argument the user insert from the terminal
    and use it to validate the folder and compress the directory.
    """

    parser = argparse.ArgumentParser(
        prog="FileCompresor",
        description="Simple file converter for logs (tar.gz)"
    )
    parser.add_argument("folder", help=" Compress the current folder")
    args = parser.parse_args()
    folder_name = str(args.folder)
    folder = f'{BASE_DIR}/{folder_name}'
    if folder_validator(folder_name):
        compress_files(folder)
        

def compress_files(root_dir):
    """
    This function compresses log files based on specified criteria.
    It takes the necessary parameters to identify which folders to compress.
    """
    date_time_format = "%Y%m%d_%H%M%S"
    d = datetime.now()
    archive_name = f"logs_archive_{d.strftime(date_time_format)}"
    make_archive(archive_name, 'gztar', root_dir)


if __name__ == "__main__":
    arg_receiver()

