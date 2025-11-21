#!/usr/bin/env python3
"""
Firefox Hotkey Closer
Closes all Firefox instances when Ctrl+Space is pressed
"""

import os
import sys
import signal
import time
import logging
from datetime import datetime
from pathlib import Path

try:
    from pynput import keyboard
    from pynput.keyboard import Key, KeyCode
except ImportError:
    print("ERROR: pynput library not found")
    print("Install it with: pip3 install pynput")
    sys.exit(1)

try:
    import psutil
except ImportError:
    print("ERROR: psutil library not found")
    print("Install it with: pip3 install psutil")
    sys.exit(1)

# Configuration
LOG_FILE = Path.home() / ".firefox_closer.log"
HOTKEY = {Key.ctrl_l, KeyCode.from_char(' ')}  # Ctrl+Space

# Set up logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(message)s',
    handlers=[
        logging.FileHandler(LOG_FILE),
        logging.StreamHandler()
    ]
)

class FirefoxCloser:
    def __init__(self):
        self.current_keys = set()
        self.listener = None

    def close_firefox_instances(self):
        """Find and close all Firefox processes"""
        logging.info("Hotkey triggered - attempting to close Firefox instances")

        firefox_processes = []

        # Find all Firefox processes
        for proc in psutil.process_iter(['pid', 'name', 'cmdline']):
            try:
                # Check if process name contains 'firefox'
                if proc.info['name'] and 'firefox' in proc.info['name'].lower():
                    firefox_processes.append(proc)
            except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass

        if not firefox_processes:
            logging.info("No Firefox processes found")
            self.show_notification("No Firefox instances running")
            return

        process_count = len(firefox_processes)
        logging.info(f"Found {process_count} Firefox process(es)")

        # Try graceful termination first
        for proc in firefox_processes:
            try:
                logging.info(f"Sending SIGTERM to process {proc.pid}")
                proc.terminate()
            except (psutil.NoSuchProcess, psutil.AccessDenied) as e:
                logging.warning(f"Could not terminate process {proc.pid}: {e}")

        # Wait for processes to terminate
        time.sleep(1)

        # Force kill any remaining processes
        for proc in firefox_processes:
            try:
                if proc.is_running():
                    logging.info(f"Force killing process {proc.pid}")
                    proc.kill()
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                pass

        logging.info("All Firefox instances closed")
        self.show_notification(f"Closed {process_count} Firefox instance(s)")

    def show_notification(self, message):
        """Show desktop notification using notify-send if available"""
        try:
            import subprocess
            subprocess.run(
                ['notify-send', 'Firefox Closer', message],
                check=False,
                stdout=subprocess.DEVNULL,
                stderr=subprocess.DEVNULL
            )
        except FileNotFoundError:
            pass  # notify-send not available

    def on_press(self, key):
        """Callback for key press events"""
        try:
            # Handle character keys
            if hasattr(key, 'char'):
                self.current_keys.add(KeyCode.from_char(key.char))
            else:
                # Handle special keys
                self.current_keys.add(key)

            # Check if hotkey combination is pressed
            if self.current_keys == HOTKEY or self.current_keys == {Key.ctrl_r, KeyCode.from_char(' ')}:
                self.close_firefox_instances()

        except AttributeError:
            pass

    def on_release(self, key):
        """Callback for key release events"""
        try:
            # Remove the key from current keys
            if hasattr(key, 'char'):
                self.current_keys.discard(KeyCode.from_char(key.char))
            else:
                self.current_keys.discard(key)

            # Exit on Ctrl+C
            if key == KeyCode.from_char('c') and (Key.ctrl_l in self.current_keys or Key.ctrl_r in self.current_keys):
                return False

        except AttributeError:
            pass

    def start(self):
        """Start listening for keyboard events"""
        logging.info("Firefox Closer started - Press Ctrl+Space to close Firefox")
        logging.info("Press Ctrl+C to exit")

        with keyboard.Listener(on_press=self.on_press, on_release=self.on_release) as self.listener:
            self.listener.join()

    def stop(self):
        """Stop the listener"""
        if self.listener:
            self.listener.stop()

def signal_handler(sig, frame):
    """Handle Ctrl+C gracefully"""
    logging.info("Firefox Closer stopped")
    sys.exit(0)

def main():
    # Register signal handler for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)

    print("=" * 50)
    print("Firefox Hotkey Closer")
    print("=" * 50)
    print()
    print("Hotkey: Ctrl+Space")
    print(f"Log file: {LOG_FILE}")
    print()
    print("Press Ctrl+Space to close all Firefox instances")
    print("Press Ctrl+C to exit")
    print()

    closer = FirefoxCloser()
    closer.start()

if __name__ == "__main__":
    main()
