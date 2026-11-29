# Fake-net-bsd-virtual-machine-python

# NetBSD Desktop Simulator

A fake NetBSD desktop environment built with Python and tkinter — 
for fun and to practice GUI programming.

## Features

- Draggable desktop icons (right-click for a context menu)
- Fake terminal that actually runs real shell commands (`cd`, `ls`, `cat`, etc.)
- `fastfetch`/`neofetch` style ASCII art system info
- Calculator app
- Text editor (notepad style)
- Custom wallpaper support

## Requirements

- Python 3
- Pillow (`pip install Pillow`)

## How to run

```bash
python3 netbsd_desktop.py
```

## Warning

The terminal runs real shell commands on your system (`subprocess` with 
`shell=True`). Don't type destructive commands like `rm -rf` unless you 
mean it — this isn't actually sandboxed, it just looks like a fake OS.

