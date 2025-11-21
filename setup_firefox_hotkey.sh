#!/bin/bash
# Setup script for Firefox hotkey closer
# This script configures Ctrl+Z to close all Firefox instances

set -e

echo "=== Firefox Hotkey Closer Setup ==="
echo ""

# Check if xbindkeys is installed
if ! command -v xbindkeys &> /dev/null; then
    echo "ERROR: xbindkeys is not installed"
    echo ""
    echo "Please install it using:"
    echo "  Ubuntu/Debian: sudo apt-get install xbindkeys"
    echo "  Fedora/RHEL:   sudo dnf install xbindkeys"
    echo "  Arch:          sudo pacman -S xbindkeys"
    exit 1
fi

echo "✓ xbindkeys is installed"

# Get the script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Make the close script executable
chmod +x "$SCRIPT_DIR/close_firefox.sh"
echo "✓ Made close_firefox.sh executable"

# Copy or link the xbindkeys config
if [ -f "$HOME/.xbindkeysrc" ]; then
    echo ""
    echo "WARNING: ~/.xbindkeysrc already exists"
    echo "Your existing configuration will be backed up to ~/.xbindkeysrc.backup"
    cp "$HOME/.xbindkeysrc" "$HOME/.xbindkeysrc.backup"
    echo "✓ Backup created"
fi

# Update the config file with the correct path
sed "s|/home/user/farmer|$SCRIPT_DIR|g" "$SCRIPT_DIR/.xbindkeysrc.firefox" > "$HOME/.xbindkeysrc"
echo "✓ Installed xbindkeys configuration to ~/.xbindkeysrc"

# Kill any existing xbindkeys process
pkill xbindkeys 2>/dev/null || true

# Start xbindkeys
xbindkeys
echo "✓ Started xbindkeys"

# Check if xbindkeys should start automatically
echo ""
echo "=== Auto-start Configuration ==="
echo ""
echo "To make this work after reboot, xbindkeys needs to start automatically."
echo ""

# Create autostart entry for GNOME/XFCE/etc
AUTOSTART_DIR="$HOME/.config/autostart"
AUTOSTART_FILE="$AUTOSTART_DIR/xbindkeys.desktop"

if [ ! -d "$AUTOSTART_DIR" ]; then
    mkdir -p "$AUTOSTART_DIR"
fi

cat > "$AUTOSTART_FILE" << 'EOF'
[Desktop Entry]
Type=Application
Name=Xbindkeys
Comment=Keyboard shortcut daemon for Firefox closer
Exec=xbindkeys
Terminal=false
StartupNotify=false
EOF

echo "✓ Created autostart entry at $AUTOSTART_FILE"

echo ""
echo "=== Setup Complete ==="
echo ""
echo "IMPORTANT NOTES:"
echo "• Ctrl+Z will now close ALL Firefox instances"
echo "• This overrides the normal Ctrl+Z (undo) behavior system-wide"
echo "• If this causes issues, you can disable it by running: pkill xbindkeys"
echo "• Logs are written to: ~/.firefox_closer.log"
echo ""
echo "To test: Open Firefox and press Ctrl+Z"
echo ""
echo "To disable permanently:"
echo "  1. Run: pkill xbindkeys"
echo "  2. Remove: rm ~/.xbindkeysrc"
echo "  3. Remove: rm $AUTOSTART_FILE"
echo ""
