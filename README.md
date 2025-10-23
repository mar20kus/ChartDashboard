# ChartDashboard

PyQt5 application for managing web chart tabs in groups with iOS Safari-style card view.

## Installation

### Requirements
- Ubuntu 24.04 LTS
- Python 3.8+

### Install Dependencies

#```bash
#pip install -r requirements.txt
#```
#
#or manually:
#
#```bash
#pip install PyQt5 PyQtWebEngine
#```

Better:
time sudo apt install python3-pyqt5.qtwebengine

## Configuration

Edit `config.ini` to define your tab groups and URLs. See `config.ini` for example structure.

### INI File Structure

```ini
[GroupX]
name = Group Display Name
rows = 2
cols = 2

[GroupX.TabY]
title = Tab Title
url = http://your-url-here
refresh = 60
```

- **refresh**: Auto-refresh interval in seconds (0 = disabled)
- **rows/cols**: Grid layout for card view

## Usage

### Start Application

```bash
python3 Main.py
```

### Features

1. **Card View**: Visual grid of all tabs in selected group
   - Double-click card to open full view
   - Thumbnails captured automatically

2. **Full View**: Single tab display
   - Press ESC or click "Back to Cards" to return
   - All web features available (scrolling, interaction)

3. **Group Management**:
   - Click "Manage Groups" in toolbar
   - Add/rename/delete groups
   - Add/edit/delete tabs within groups

4. **Grid Configuration**:
   - Adjust rows and columns dynamically
   - Settings saved per group

5. **Auto-Refresh**:
   - Configure per tab in group manager
   - Independent refresh intervals

### Keyboard Shortcuts

- **ESC**: Return to card view from full view

## File Structure

```
ChartDashboard/
├── Main.py                    # Entry point
├── MainWindow.py              # Main application window
├── ConfigManager.py           # INI configuration handling
├── WebTabWidget.py            # Web view with auto-refresh
├── CardView.py                # Grid card view
├── GroupManagerDialog.py      # Group/tab management GUI
├── config.ini                 # Configuration file
├── requirements.txt           # Python dependencies
└── README.md                  # This file
```

## Version Info

```bash
python3 Main.py -v
```
