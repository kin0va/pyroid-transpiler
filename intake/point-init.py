import numpy
import json
import typing


def file_to_lines(file: typing.IO) -> typing.List[str]:
    return file.read().splitlines()
 
