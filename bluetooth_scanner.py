import asyncio
import os
import threading
import tkinter as tk
from tkinter import ttk

# Ensure bleak is installed
try:
    from bleak import BleakScanner
except ImportError:
    os.system('pip install bleak')
    from bleak import BleakScanner


class BLEScannerApp:
    def __init__(self, root):
        self.root = root
        self.root.title("BLE Scanner")
        self.root.geometry("600x400")

        # Mask option
        self.mask_var = tk.BooleanVar(value=True)
        self.mask_check = ttk.Checkbutton(
            root, text="Mask MAC (XX:XX:XX...)", variable=self.mask_var
        )
        self.mask_check.pack(pady=5)

        # Scan button
        self.scan_btn = ttk.Button(root, text="Scan Devices", command=self.start_scan)
        self.scan_btn.pack(pady=5)

        # Results text box
        self.text_area = tk.Text(root, wrap=tk.WORD, height=15, width=70)
        self.text_area.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)

    def log(self, message):
        """Append message to text area."""
        self.text_area.insert(tk.END, message + "\n")
        self.text_area.see(tk.END)

    async def scan_and_connect(self):
        """Perform BLE scan."""
        self.log("Scanning for BLE devices...")
        devices = await BleakScanner.discover()

        if not devices:
            self.log("No devices found.")
            return

        for device in devices:
            addr = device.address
            if self.mask_var.get():
                parts = addr.split(":")
                if len(parts) == 6:
                    addr = "XX:XX:XX:" + ":".join(parts[-3:])
            self.log(f"Found device: {device.name or 'Unknown'} - {addr}")

    def start_scan(self):
        """Run asyncio scan in a separate thread so GUI doesn’t freeze."""
        threading.Thread(target=self.run_scan, daemon=True).start()

    def run_scan(self):
        asyncio.run(self.scan_and_connect())


if __name__ == "__main__":
    root = tk.Tk()
    app = BLEScannerApp(root)
    root.mainloop()
