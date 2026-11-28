<div align="center">

![Animated header](https://capsule-render.vercel.app/api?type=waving&color=0:111827,100:0F766E&height=180&section=header&text=CIDR%20Overlap%20Audit&fontSize=38&fontColor=FFFFFF&animation=fadeIn)

[![Typing SVG](https://readme-typing-svg.demolab.com?font=Fira+Code&weight=600&size=20&pause=900&color=14B8A6&center=true&vCenter=true&width=720&lines=Find+conflicting+network+ranges+before+they+cause+trouble.)](https://git.io/typing-svg)

[![License](https://img.shields.io/github/license/CyberLoop-dev/cidr-overlap-audit)](LICENSE)
[![Top language](https://img.shields.io/github/languages/top/CyberLoop-dev/cidr-overlap-audit)](https://github.com/CyberLoop-dev/cidr-overlap-audit)
[![Stars](https://img.shields.io/github/stars/CyberLoop-dev/cidr-overlap-audit?style=social)](https://github.com/CyberLoop-dev/cidr-overlap-audit/stargazers)
[![Last commit](https://img.shields.io/github/last-commit/CyberLoop-dev/cidr-overlap-audit)](https://github.com/CyberLoop-dev/cidr-overlap-audit/commits/main)

<img src="assets/mark.svg" width="104" alt="CIDR Overlap Audit project mark">

</div>

## 🧭 Overview

A small, read-only command-line utility for checking IPv4 and IPv6 CIDR ranges in a local inventory. It identifies exact duplicates, containment, and partial overlaps with source line numbers.

## ✨ Features

- 🧮 Parses IPv4 and IPv6 CIDR entries with the Python standard library.
- 🔎 Detects duplicates, containment, and partial overlaps.
- 🧾 Reports invalid entries with line numbers and parser messages.
- 📦 Supports human-readable and JSON output; never contacts or changes network devices.

## 🖥️ Demo

Run the sample inventory locally. No hosted demo or network access is required.

## ⚡ Quick Start

```bash
python -m pip install -e .
cidr-overlap-audit examples/networks.txt
cidr-overlap-audit examples/networks.txt --json
```

## 🧰 Tech Stack

- **Python 3.10+** — standard-library ipaddress, argparse, and JSON output.
- **License** — MIT

## 🗂️ Folder Structure

```text
cidr-overlap-audit/
├── assets/mark.svg
├── examples/networks.txt
├── src/cidr_overlap_audit/
│   ├── __init__.py
│   └── cli.py
├── tests/test_cli.py
├── .gitignore
├── LICENSE
├── pyproject.toml
└── README.md
```

## 🛣️ Roadmap

- [ ] Add CSV input with a configurable CIDR column.
- [ ] Add optional grouping labels for network inventories.
- [ ] Add property-based tests for edge-case address ranges.

## 🤝 Contributing

Issues and pull requests are welcome. Keep changes focused, document behavior, and add tests for new parsing or validation rules.

## 📄 License

Released under the [MIT License](LICENSE).

<div align="center">

![Animated footer](https://capsule-render.vercel.app/api?type=waving&color=0:0F766E,100:111827&height=110&section=footer&animation=fadeIn)

</div>
