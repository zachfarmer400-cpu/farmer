# Firefox Hotkey Closer

Close all Firefox browser instances with a single keyboard shortcut (Ctrl+Z).

## ⚠️ Important Warning

**Ctrl+Z is typically used for "undo" in most applications.** This tool will override that behavior system-wide when active. Consider using a different key combination if this causes conflicts with your workflow.

## Features

- 🔥 Instantly close all Firefox instances with Ctrl+Z
- 📝 Logs all actions to `~/.firefox_closer.log` for debugging
- 🔔 Desktop notifications (if `notify-send` is available)
- 🚀 Auto-starts on system boot
- 🛡️ Graceful shutdown with fallback to force kill

## Requirements

- Linux with X11 (not Wayland)
- `xbindkeys` package
- `pgrep` and `pkill` utilities (usually pre-installed)

## Installation

1. **Install xbindkeys** (if not already installed):

   ```bash
   # Ubuntu/Debian
   sudo apt-get install xbindkeys

   # Fedora/RHEL
   sudo dnf install xbindkeys

   # Arch Linux
   sudo pacman -S xbindkeys
   ```

2. **Run the setup script**:

   ```bash
   ./setup_firefox_hotkey.sh
   ```

   This will:
   - Make the necessary scripts executable
   - Install the xbindkeys configuration
   - Start xbindkeys
   - Configure auto-start on boot

## Usage

1. **Press Ctrl+Z** anywhere on your desktop to close all Firefox instances

2. **Check logs** (optional):
   ```bash
   tail -f ~/.firefox_closer.log
   ```

## How It Works

1. **xbindkeys** listens for the Ctrl+Z key combination globally
2. When pressed, it executes `close_firefox.sh`
3. The script finds all Firefox processes and sends SIGTERM (graceful shutdown)
4. After 1 second, any remaining processes are force-killed with SIGKILL
5. A desktop notification is shown (if available)

## Customization

### Change the Hotkey

Edit `~/.xbindkeysrc` and replace the key combination:

```bash
# Example: Use Ctrl+Shift+Q instead
"bash /home/user/farmer/close_firefox.sh"
    Control+Shift + q
```

Then restart xbindkeys:
```bash
pkill xbindkeys && xbindkeys
```

### Available Key Combinations

- `Control + key` - Ctrl+key
- `Shift + key` - Shift+key
- `Alt + key` or `Mod1 + key` - Alt+key
- `Super_L + key` or `Mod4 + key` - Super/Windows key
- Combine modifiers: `Control+Shift + key`

Common key names: `a-z`, `F1-F12`, `Escape`, `Return`, `space`, `Delete`, etc.

## Troubleshooting

### Hotkey doesn't work

1. Check if xbindkeys is running:
   ```bash
   pgrep xbindkeys
   ```

2. If not running, start it:
   ```bash
   xbindkeys
   ```

3. Test the configuration:
   ```bash
   xbindkeys -k
   # Then press your hotkey to see if it's detected
   ```

### Conflicts with other applications

If Ctrl+Z conflicts with your workflow:

1. Choose a different key combination (see Customization above)
2. Recommended alternatives:
   - `Control+Alt + f` (Ctrl+Alt+F)
   - `Control+Shift + Escape` (similar to Windows Task Manager)
   - `Super_L + q` (Super/Windows + Q)

### Wayland compatibility

This tool uses xbindkeys which requires X11. On Wayland, you'll need to use your desktop environment's native hotkey settings instead.

## Disabling

### Temporary (until reboot)
```bash
pkill xbindkeys
```

### Permanent
```bash
pkill xbindkeys
rm ~/.xbindkeysrc
rm ~/.config/autostart/xbindkeys.desktop
```

## Files Created

- `close_firefox.sh` - Main script that closes Firefox
- `.xbindkeysrc.firefox` - xbindkeys configuration template
- `setup_firefox_hotkey.sh` - Installation script
- `~/.xbindkeysrc` - Active xbindkeys configuration (in home directory)
- `~/.config/autostart/xbindkeys.desktop` - Auto-start configuration
- `~/.firefox_closer.log` - Log file for debugging

## Security Notes

- The script only affects Firefox processes
- Uses standard Linux signals (SIGTERM/SIGKILL)
- Runs with your user privileges (not root)
- All actions are logged to `~/.firefox_closer.log`

## License

This tool is provided as-is for personal use.
