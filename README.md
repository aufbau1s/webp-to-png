# Convert to PNG

A small Windows utility that adds **Convert to PNG** to the File Explorer
right-click menu for images. The converted PNG is saved beside the original;
the original is never changed or deleted.

## Install

1. Right-click `install.ps1` and choose **Run with PowerShell**.
2. Right-click a WebP or other image file and choose **Convert to PNG**.

On Windows 11, the command may appear under **Show more options**. The utility
uses your existing Python and Pillow installation and installs only for your
Windows account, so administrator access is not required.

If the intended PNG filename already exists, the result is named
`name_converted.png`, then `name_converted_2.png`, and so on.

Animated images are converted using their first frame.

## Uninstall

Right-click `uninstall.ps1` and choose **Run with PowerShell**.

## Test

```powershell
python -m unittest -v
```
