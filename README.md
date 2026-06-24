# Subnet_calc

[![Release](https://img.shields.io/github/v/release/GunhoJin/subnet-calc)](https://github.com/GunhoJin/subnet-calc/releases)
[![Python](https://img.shields.io/badge/Python-3.13+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white)](https://www.microsoft.com/windows)

Windows GUI subnet calculator for IPv4 and IPv6.

> Fast prefix lookup, clean output, and copy-friendly results.

## Screenshots

<p align="center">
  <img src="docs/screenshot-main.png" alt="Subnet_calc main window" width="720">
</p>

> Add your app screenshot to `docs/screenshot-main.png` to show the UI here.

## Highlights

- IPv4 and IPv6 mode switch
- Prefix-only subnet output
- Optional address input for full network details
- Enter key support
- Copy output with one click

## Preview

> Screenshot shown above. Replace it with a fresh capture whenever the UI changes.

## Run

```bash
python src/subnet_calc/main.py
```

## Build

```bash
python -m PyInstaller --noconfirm --clean --onefile --noconsole --name Subnet_calc src/subnet_calc/main.py
```

## Output

| Mode | Shows |
| --- | --- |
| IPv4 | Network, netmask, wildcard, broadcast, first host, last host, total IPs, usable hosts |
| IPv6 | Subnet mask, total IPs |

## Notes

- Leave the address field empty to show subnet-only output.
- Enter an address to show full network details for that prefix.

---

# 서브넷 계산기

[![Release](https://img.shields.io/github/v/release/GunhoJin/subnet-calc)](https://github.com/GunhoJin/subnet-calc/releases)
[![Python](https://img.shields.io/badge/Python-3.13+-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?logo=windows&logoColor=white)](https://www.microsoft.com/windows)

IPv4와 IPv6를 지원하는 Windows GUI 서브넷 계산기입니다.

> 프리픽스만으로 빠르게 서브넷 정보를 보고, 결과를 쉽게 복사할 수 있습니다.

## 스크린샷

<p align="center">
  <img src="docs/screenshot-main.png" alt="서브넷 계산기 메인 창" width="720">
</p>

> 스크린샷 파일을 `docs/screenshot-main.png`로 넣으면 여기에 표시됩니다.

## 주요 기능

- IPv4 / IPv6 모드 전환
- 프리픽스만 입력하는 서브넷 출력
- 주소를 넣으면 전체 네트워크 정보 출력
- Enter 키로 계산 실행
- 결과 복사 버튼 제공

## 실행

```bash
python src/subnet_calc/main.py
```

## 빌드

```bash
python -m PyInstaller --noconfirm --clean --onefile --noconsole --name Subnet_calc src/subnet_calc/main.py
```

## 출력 항목

| 모드 | 출력 내용 |
| --- | --- |
| IPv4 | 네트워크 주소, 서브넷 마스크, 와일드카드, 브로드캐스트, 첫 호스트, 마지막 호스트, 전체 IP 수, 사용 가능 호스트 수 |
| IPv6 | 서브넷 마스크, 전체 IP 수 |

## 참고

- 주소를 비워 두면 서브넷 정보만 표시됩니다.
- 주소를 입력하면 해당 프리픽스 기준의 전체 네트워크 정보가 표시됩니다.
