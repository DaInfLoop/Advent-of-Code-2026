from typing import Optional
import pathlib

def get_input(filename: str) -> str:
    path = pathlib.Path("inputs/"+filename).with_suffix(".txt")
    return path.read_text()