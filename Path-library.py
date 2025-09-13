# Path class for accessing files and directories.

from pathlib import Path

path = Path(r"ecommarce/__init__.py")
print(path)

# accessing home directory
home_dir = Path.home()
print(home_dir)

# some path methods-
path = Path(r"ecommarce/__init__.py")
# return boolean
print(f"Is exists? {path.exists()}")
print("Is a file?", path.is_file())
print("Is a directory?", path.is_dir())

# with fuction reference
print(path.name)  # return then print: full name with extention
print(path.stem)  # return then print: name without extention.
print(path.suffix)  # return then print: only extention or suffix.
print(path.parent)  # return then print: parent directory.

# some more Useful methods
# creating file in current location or path.
new_path = path.with_name("file.txt")
print(new_path)
print(path)

print(path.absolute)  # printing full path
print(new_path.absolute)

suffix_with = path.with_suffix(".py")
print(suffix_with)
