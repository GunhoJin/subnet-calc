from __future__ import annotations

import ipaddress
import tkinter as tk
from tkinter import ttk


class SubnetCalcApp(tk.Tk):
    def __init__(self) -> None:
        super().__init__()
        self.title("Subnet_calc")
        self.geometry("760x560")
        self.minsize(700, 520)

        self.mode = tk.StringVar(value="IPv4")
        self.status_text = tk.StringVar()
        self.address_var = tk.StringVar()
        self.prefix_var = tk.StringVar()
        self.result_text = tk.StringVar()

        self._build_style()
        self._build_ui()
        self._set_mode("IPv4")

    def _build_style(self) -> None:
        style = ttk.Style(self)
        style.theme_use("clam")
        style.configure(".", font=("Segoe UI", 10))
        style.configure("App.TFrame", background="#f4f7fb")
        style.configure("Hero.TFrame", background="#1f3a5f")
        style.configure("HeroTitle.TLabel", background="#1f3a5f", foreground="white", font=("Segoe UI", 20, "bold"))
        style.configure("HeroBody.TLabel", background="#1f3a5f", foreground="#dbeafe", font=("Segoe UI", 10))
        style.configure("Section.TLabelframe", background="#f4f7fb", padding=12)
        style.configure("Section.TLabelframe.Label", background="#f4f7fb", foreground="#0f172a", font=("Segoe UI", 10, "bold"))
        style.configure("TLabel", background="#f4f7fb", foreground="#0f172a")
        style.configure("TButton", padding=(16, 10), font=("Segoe UI", 11, "bold"))
        style.map("TButton", foreground=[("active", "#0f172a")])
        style.configure("Primary.TButton", padding=(18, 11), background="#2563eb", foreground="white", font=("Segoe UI", 11, "bold"))
        style.map(
            "Primary.TButton",
            background=[("active", "#1d4ed8"), ("pressed", "#1e40af")],
            foreground=[("active", "white"), ("pressed", "white")],
        )
        style.configure("Mode.TButton", padding=(16, 10), font=("Segoe UI", 11, "bold"))
        style.map(
            "Mode.TButton",
            background=[("active", "#dbeafe"), ("pressed", "#bfdbfe")],
            foreground=[("active", "#0f172a"), ("pressed", "#0f172a")],
        )

    def _build_ui(self) -> None:
        root = ttk.Frame(self, style="App.TFrame", padding=16)
        root.pack(fill="both", expand=True)

        hero = ttk.Frame(root, style="Hero.TFrame", padding=18)
        hero.pack(fill="x", pady=(0, 14))

        ttk.Label(hero, text="Subnet Calculator", style="HeroTitle.TLabel").pack(anchor="w")
        ttk.Label(
            hero,
            text="Switch between IPv4 and IPv6. Enter only a prefix to show subnet details, or add an address for full network output.",
            style="HeroBody.TLabel",
            wraplength=680,
        ).pack(anchor="w", pady=(6, 0))

        mode_row = ttk.Frame(root, style="App.TFrame")
        mode_row.pack(fill="x", pady=(0, 14))

        self.v4_button = ttk.Button(mode_row, text="IPv4", style="Mode.TButton", command=lambda: self._set_mode("IPv4"))
        self.v4_button.pack(side="left", padx=(0, 8))

        self.v6_button = ttk.Button(mode_row, text="IPv6", style="Mode.TButton", command=lambda: self._set_mode("IPv6"))
        self.v6_button.pack(side="left")

        self.mode_label = ttk.Label(mode_row, text="", font=("Segoe UI", 11, "bold"))
        self.mode_label.pack(side="right")

        content = ttk.Frame(root, style="App.TFrame")
        content.pack(fill="both", expand=True)

        left = ttk.LabelFrame(content, text="Input", style="Section.TLabelframe")
        left.pack(side="left", fill="both", expand=True, padx=(0, 10))

        input_grid = ttk.Frame(left, style="App.TFrame")
        input_grid.pack(fill="x")

        self.address_label = ttk.Label(input_grid, text="Address (optional)")
        self.address_label.grid(row=0, column=0, sticky="w", pady=6, padx=(0, 8))
        self.address_entry = ttk.Entry(input_grid, textvariable=self.address_var)
        self.address_entry.grid(row=0, column=1, sticky="ew", pady=6)

        self.prefix_label = ttk.Label(input_grid, text="Prefix")
        self.prefix_label.grid(row=1, column=0, sticky="w", pady=6, padx=(0, 8))
        self.prefix_entry = ttk.Entry(input_grid, textvariable=self.prefix_var)
        self.prefix_entry.grid(row=1, column=1, sticky="ew", pady=6)

        input_grid.columnconfigure(1, weight=1)

        self.detail_label = ttk.Label(left, text="", wraplength=300)
        self.detail_label.pack(anchor="w", pady=(10, 14))

        action_row = ttk.Frame(left, style="App.TFrame")
        action_row.pack(fill="x", pady=(0, 10))

        self.calculate_button = ttk.Button(action_row, text="Calculate", style="Primary.TButton", command=self.calculate)
        self.calculate_button.pack(side="left")

        ttk.Button(action_row, text="Copy Output", command=self.copy_output).pack(side="left", padx=(8, 0))

        ttk.Label(left, text="Press Enter to calculate. Leave address empty for subnet-only output.").pack(anchor="w")

        right = ttk.LabelFrame(content, text="Result", style="Section.TLabelframe")
        right.pack(side="left", fill="both", expand=True, padx=(10, 0))

        result_wrap = ttk.Frame(right, style="App.TFrame")
        result_wrap.pack(fill="both", expand=True)

        self.result_box = tk.Text(
            result_wrap,
            wrap="word",
            height=18,
            relief="flat",
            padx=12,
            pady=12,
            bg="#ffffff",
            fg="#0f172a",
            insertbackground="#0f172a",
            font=("Consolas", 10),
        )
        self.result_box.pack(fill="both", expand=True)
        self.result_box.configure(state="disabled")

        self.status_label = ttk.Label(root, textvariable=self.status_text)
        self.status_label.pack(anchor="w", pady=(12, 0))

        self.bind("<Return>", self._on_enter)
        self.address_entry.bind("<Return>", self._on_enter)
        self.prefix_entry.bind("<Return>", self._on_enter)

    def _set_mode(self, mode: str) -> None:
        self.mode.set(mode)
        self.mode_label.config(text=f"Current Mode: {mode}")

        if mode == "IPv4":
            self.address_label.config(text="IPv4 Address (optional)")
            self.prefix_label.config(text="IPv4 Prefix")
            self.detail_label.config(
                text="Enter a prefix such as 24. If you also enter an IPv4 address, the full network details will be shown."
            )
            if not self.prefix_var.get():
                self.prefix_var.set("24")
        else:
            self.address_label.config(text="IPv6 Address (optional)")
            self.prefix_label.config(text="IPv6 Prefix")
            self.detail_label.config(
                text="Enter a prefix such as 64. If you also enter an IPv6 address, the full network details will be shown."
            )
            if not self.prefix_var.get():
                self.prefix_var.set("64")

        self.status_text.set(f"{mode} mode selected.")

    def _on_enter(self, _event: tk.Event) -> str:
        self.calculate()
        return "break"

    def calculate(self) -> None:
        mode = self.mode.get()
        address = self.address_var.get().strip()
        prefix_text = self.prefix_var.get().strip()

        if not prefix_text:
            self._set_result("Enter a prefix.")
            self.status_text.set("Missing input.")
            return

        try:
            prefix = int(prefix_text)
        except ValueError:
            self._set_result("Prefix must be a number.")
            self.status_text.set("Invalid prefix.")
            return

        try:
            if mode == "IPv4":
                self._calculate_ipv4(address, prefix)
            else:
                self._calculate_ipv6(address, prefix)
        except ValueError as exc:
            self._set_result(f"Input error: {exc}")
            self.status_text.set("Calculation failed.")

    def _calculate_ipv4(self, address: str, prefix: int) -> None:
        if not 0 <= prefix <= 32:
            raise ValueError("IPv4 prefix must be between 0 and 32.")

        network = ipaddress.IPv4Network(f"0.0.0.0/{prefix}")
        addresses = network.num_addresses
        usable_hosts = max(addresses - 2, 0) if prefix <= 30 else addresses
        wildcard = ipaddress.IPv4Address(int(network.hostmask))

        if not address:
            lines = [
                "IPv4 Subnet Only",
                f"Prefix        : /{prefix}",
                f"Subnet Mask   : {network.netmask}",
                f"Wildcard      : {wildcard}",
                f"Total IPs     : {addresses}",
                f"Usable Hosts  : {usable_hosts}",
            ]
            self._set_result("\n".join(lines))
            self.status_text.set("IPv4 subnet output complete.")
            return

        interface = ipaddress.IPv4Interface(f"{address}/{prefix}")
        network = interface.network
        addresses = network.num_addresses
        usable_hosts = max(addresses - 2, 0) if prefix <= 30 else addresses

        if addresses <= 2:
            first_host = str(network.network_address)
            last_host = str(network.broadcast_address)
        else:
            first_host = str(network.network_address + 1)
            last_host = str(network.broadcast_address - 1)

        lines = [
            "IPv4 Calculation",
            f"Input Address : {interface.ip}",
            f"Prefix        : /{prefix}",
            f"Network       : {network.network_address}/{network.prefixlen}",
            f"Netmask       : {network.netmask}",
            f"Wildcard      : {wildcard}",
            f"Broadcast     : {network.broadcast_address}",
            f"First Host    : {first_host}",
            f"Last Host     : {last_host}",
            f"Total IPs     : {addresses}",
            f"Usable Hosts  : {usable_hosts}",
        ]
        self._set_result("\n".join(lines))
        self.status_text.set("IPv4 calculation complete.")

    def _calculate_ipv6(self, address: str, prefix: int) -> None:
        if not 0 <= prefix <= 128:
            raise ValueError("IPv6 prefix must be between 0 and 128.")

        network = ipaddress.IPv6Network(f"::/{prefix}")
        addresses = network.num_addresses
        last_address = network.network_address + (addresses - 1)

        if not address:
            lines = [
                "IPv6 Subnet Only",
                f"Prefix        : /{prefix}",
                f"Subnet Mask   : {network.netmask.compressed}",
                f"Total IPs     : {addresses}",
            ]
            self._set_result("\n".join(lines))
            self.status_text.set("IPv6 subnet output complete.")
            return

        interface = ipaddress.IPv6Interface(f"{address}/{prefix}")
        network = interface.network
        addresses = network.num_addresses
        last_address = network.network_address + (addresses - 1)

        lines = [
            "IPv6 Calculation",
            f"Input Address : {interface.ip.compressed}",
            f"Prefix        : /{prefix}",
            f"Network       : {network.network_address.compressed}/{network.prefixlen}",
            f"Subnet Mask   : {network.netmask.compressed}",
            f"First Address : {network.network_address.compressed}",
            f"Last Address  : {last_address.compressed}",
            f"Total IPs     : {addresses}",
        ]
        self._set_result("\n".join(lines))
        self.status_text.set("IPv6 calculation complete.")

    def _set_result(self, text: str) -> None:
        self.result_box.configure(state="normal")
        self.result_box.delete("1.0", "end")
        self.result_box.insert("1.0", text)
        self.result_box.configure(state="disabled")

    def copy_output(self) -> None:
        text = self.result_box.get("1.0", "end-1c").strip()
        if not text:
            self.status_text.set("Nothing to copy.")
            return

        self.clipboard_clear()
        self.clipboard_append(text)
        self.update_idletasks()
        self.status_text.set("Output copied to clipboard.")


def main() -> None:
    app = SubnetCalcApp()
    app.mainloop()


if __name__ == "__main__":
    main()
