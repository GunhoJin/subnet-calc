# Subnet_calc

Subnet_calc is a Windows GUI subnet calculator for IPv4 and IPv6.

## Features

- IPv4 / IPv6 mode switch
- Prefix-only subnet output
- Optional address input for full network details
- Enter key support
- Copyable result output

## Run

```bash
python src/subnet_calc/main.py
```

## Build

```bash
python -m PyInstaller --noconfirm --clean --onefile --noconsole --name Subnet_calc src/subnet_calc/main.py
```

## Notes

- IPv4 output includes network, netmask, wildcard, broadcast, first host, last host, total IPs, and usable hosts.
- IPv6 output includes subnet mask and total IPs.
