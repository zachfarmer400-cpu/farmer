# Firefox Hotkey Closer (Python Version)

Close all Firefox browser instances with a single keyboard shortcut (Ctrl+Space) using a pure Python solution.

## Features

- 🔥 Instantly close all Firefox instances with Ctrl+Space
- 🐍 Pure Python implementation - no external tools required
- 📝 Logs all actions to `~/.firefox_closer.log`
- 🔔 Desktop notifications (if `notify-send` is available)
- 🚀 Auto-starts on system boot via systemd
- 🛡️ Graceful shutdown with fallback to force kill
- 💻 Easy to manage with systemd commands

## Requirements

- Python 3.6 or higher
- pip3 (Python package manager)
- Linux with systemd (most modern distributions)

## Quick Installation

1. **Clone the repository and navigate to it**:
   ```bash
   cd /path/to/farmer
   ```

2. **Run the setup script**:
   ```bash
   ./setup_python_closer.sh
   ```

   This will:
   - Install required Python packages (`pynput`, `psutil`)
   - Create a systemd service for auto-start
   - Start the service immediately

3. **Test it**: Open Firefox and press **Ctrl+Space**!

## Manual Installation

If you prefer to install manually:

1. **Install Python dependencies**:
   ```bash
   pip3 install --user pynput psutil
   ```

2. **Make the script executable**:
   ```bash
   chmod +x firefox_closer.py
   ```

3. **Run it**:
   ```bash
   ./firefox_closer.py
   ```

## Usage

### Basic Usage

The service runs automatically in the background after installation. Simply press **Ctrl+Space** anywhere on your desktop to close all Firefox instances.

### Service Management

Control the background service using systemd commands:

```bash
# Start the service
systemctl --user start firefox-closer.service

# Stop the service
systemctl --user stop firefox-closer.service

# Restart the service
systemctl --user restart firefox-closer.service

# Check service status
systemctl --user status firefox-closer.service

# View live logs
journalctl --user -u firefox-closer.service -f

# View application logs
tail -f ~/.firefox_closer.log
```

### Running Manually (Without Systemd)

If you prefer to run the script manually without systemd:

```bash
./firefox_closer.py
```

Press Ctrl+C to stop the script.

## How It Works

1. The Python script uses the **pynput** library to listen for keyboard events globally
2. When Ctrl+Space is pressed, it triggers the Firefox closing function
3. The script uses **psutil** to find all Firefox processes
4. It sends SIGTERM (graceful shutdown) to all Firefox processes
5. After 1 second, any remaining processes are force-killed with SIGKILL
6. A desktop notification is shown (if `notify-send` is available)

## Customization

### Change the Hotkey

Edit `firefox_closer.py` and modify the `HOTKEY` variable (around line 34):

```python
# Change to Ctrl+Shift+Q
HOTKEY = {Key.ctrl_l, Key.shift, KeyCode.from_char('q')}
```

Available keys:
- `Key.ctrl_l`, `Key.ctrl_r` - Left/Right Ctrl
- `Key.shift`, `Key.shift_r` - Left/Right Shift
- `Key.alt_l`, `Key.alt_r` - Left/Right Alt
- `KeyCode.from_char('any_character')` - Any letter or character

After changing, restart the service:
```bash
systemctl --user restart firefox-closer.service
```

## Troubleshooting

### Script doesn't detect keypresses

1. **Check if the service is running**:
   ```bash
   systemctl --user status firefox-closer.service
   ```

2. **Check for errors in logs**:
   ```bash
   journalctl --user -u firefox-closer.service -n 50
   ```

3. **Verify Python packages are installed**:
   ```bash
   python3 -c "import pynput, psutil; print('OK')"
   ```

### Permission denied errors

The script needs to be able to read keyboard input. This usually works for the user running the script, but if you encounter issues:

1. Make sure you're running it as your regular user (not root)
2. Check if your user is in the `input` group:
   ```bash
   groups $USER
   ```

### Service doesn't start on boot

1. **Enable lingering for your user** (allows user services to start at boot):
   ```bash
   loginctl enable-linger $USER
   ```

2. **Check if the service is enabled**:
   ```bash
   systemctl --user is-enabled firefox-closer.service
   ```

### Conflicts with IDE autocomplete

If Ctrl+Space conflicts with your IDE's autocomplete feature, simply change the hotkey (see Customization section above).

Recommended alternatives:
- `Ctrl+Alt+F`
- `Ctrl+Shift+Escape`
- `Super+Q` (Windows/Meta key + Q)

## Disabling

### Temporary (until next boot)
```bash
systemctl --user stop firefox-closer.service
```

### Permanent
```bash
systemctl --user stop firefox-closer.service
systemctl --user disable firefox-closer.service
rm ~/.config/systemd/user/firefox-closer.service
```

## Files

- `firefox_closer.py` - Main Python script
- `setup_python_closer.sh` - Automated setup script
- `~/.config/systemd/user/firefox-closer.service` - Systemd service file
- `~/.firefox_closer.log` - Application log file

## Advantages Over Shell Script Version

✅ No external dependencies (xbindkeys not required)
✅ Better cross-platform Python code
✅ Easier to customize and modify
✅ Better process management with psutil
✅ Integrated with systemd for modern Linux systems
✅ More robust error handling

## Security Notes

- The script only affects Firefox processes owned by your user
- Uses standard process signals (SIGTERM/SIGKILL)
- Runs with your user privileges (not root)
- All actions are logged for transparency

## Uninstall

```bash
systemctl --user stop firefox-closer.service
systemctl --user disable firefox-closer.service
rm ~/.config/systemd/user/firefox-closer.service
pip3 uninstall pynput psutil
```

## License

This tool is provided as-is for personal use.
