#!/bin/bash
# Setup script for Python-based Firefox closer
# This script installs dependencies and configures auto-start

set -e

echo "=== Firefox Hotkey Closer (Python) Setup ==="
echo ""

# Check if Python 3 is installed
if ! command -v python3 &> /dev/null; then
    echo "ERROR: Python 3 is not installed"
    echo ""
    echo "Please install it using:"
    echo "  Ubuntu/Debian: sudo apt-get install python3 python3-pip"
    echo "  Fedora/RHEL:   sudo dnf install python3 python3-pip"
    echo "  Arch:          sudo pacman -S python python-pip"
    exit 1
fi

echo "✓ Python 3 is installed ($(python3 --version))"

# Check if pip is installed
if ! command -v pip3 &> /dev/null; then
    echo "ERROR: pip3 is not installed"
    echo ""
    echo "Please install it using:"
    echo "  Ubuntu/Debian: sudo apt-get install python3-pip"
    echo "  Fedora/RHEL:   sudo dnf install python3-pip"
    echo "  Arch:          sudo pacman -S python-pip"
    exit 1
fi

echo "✓ pip3 is installed"

# Get the script directory
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

# Install required Python packages
echo ""
echo "Installing required Python packages..."
pip3 install --user pynput psutil || {
    echo ""
    echo "ERROR: Failed to install Python packages"
    echo "Try running: pip3 install --user pynput psutil"
    exit 1
}

echo "✓ Python packages installed (pynput, psutil)"

# Make the script executable
chmod +x "$SCRIPT_DIR/firefox_closer.py"
echo "✓ Made firefox_closer.py executable"

# Create systemd user service
echo ""
echo "=== Auto-start Configuration ==="
echo ""

SYSTEMD_DIR="$HOME/.config/systemd/user"
SERVICE_FILE="$SYSTEMD_DIR/firefox-closer.service"

mkdir -p "$SYSTEMD_DIR"

cat > "$SERVICE_FILE" << EOF
[Unit]
Description=Firefox Hotkey Closer
After=graphical-session.target

[Service]
Type=simple
ExecStart=$SCRIPT_DIR/firefox_closer.py
Restart=on-failure
RestartSec=5

[Install]
WantedBy=default.target
EOF

echo "✓ Created systemd service: $SERVICE_FILE"

# Reload systemd and enable the service
systemctl --user daemon-reload
systemctl --user enable firefox-closer.service
echo "✓ Enabled auto-start service"

# Start the service
systemctl --user start firefox-closer.service
echo "✓ Started firefox-closer service"

echo ""
echo "=== Setup Complete ==="
echo ""
echo "IMPORTANT NOTES:"
echo "• Ctrl+Space will now close ALL Firefox instances"
echo "• The service is running in the background"
echo "• Logs are written to: ~/.firefox_closer.log"
echo ""
echo "Service Management Commands:"
echo "  Start:   systemctl --user start firefox-closer.service"
echo "  Stop:    systemctl --user stop firefox-closer.service"
echo "  Restart: systemctl --user restart firefox-closer.service"
echo "  Status:  systemctl --user status firefox-closer.service"
echo "  Logs:    journalctl --user -u firefox-closer.service -f"
echo ""
echo "To test: Open Firefox and press Ctrl+Space"
echo ""
echo "To disable permanently:"
echo "  systemctl --user stop firefox-closer.service"
echo "  systemctl --user disable firefox-closer.service"
echo ""
