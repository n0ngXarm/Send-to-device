# Send to Device

<p align="center"><img src="assets/logo.png" width="160" alt="Send-to-device logo"></p>

<p align="center">
  <img src="https://img.shields.io/badge/License-MIT-blue.svg" alt="License: MIT">
  <img src="https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20macOS-orange.svg" alt="Platform">
  <img src="https://img.shields.io/badge/Tailscale-Taildrop-informational.svg" alt="Tailscale Taildrop">
  <a href="https://github.com/n0ngXarm/Send-to-device/actions/workflows/windows-installer.yml"><img src="https://github.com/n0ngXarm/Send-to-device/actions/workflows/windows-installer.yml/badge.svg" alt="Windows Installer CI"></a>
  <a href="https://ko-fi.com/n0ngXarm"><img src="https://img.shields.io/badge/Ko--fi-F16061?style=flat&logo=ko-fi&logoColor=white" alt="Ko-fi"></a>
  <a href="https://buymeacoffee.com/n0ngXarm"><img src="https://img.shields.io/badge/Buy_Me_A_Coffee-FFDD00?style=flat&logo=buy-me-a-coffee&logoColor=black" alt="Buy Me A Coffee"></a>
</p>

<p align="center">
  <a href="https://github.com/n0ngXarm/Send-to-device/releases/download/v1.1.0/SendToDevice-1.1.0-windows-x64-setup.exe"><img src="https://img.shields.io/badge/Download-Windows%201.1.0%20Setup.exe-107973?style=for-the-badge" alt="Download Windows Setup.exe"></a>
  <a href="https://github.com/n0ngXarm/Send-to-device/releases/latest"><img src="https://img.shields.io/badge/Releases-Latest%20v1.1.0-205b97?style=for-the-badge" alt="Latest Release"></a>
</p>

<p align="center"><b>ใช้ฟรี 100%</b> · Linux ใช้หน้าต่าง Native GNOME GTK4/Libadwaita · Windows มี Setup.exe + เมนู Send To</p>

แอปส่งไฟล์ระหว่าง **เครื่องของคุณเอง** ผ่าน Tailscale Taildrop รองรับ Linux, Windows และ macOS

- แสดงชื่อเครื่อง **พร้อม IP เสมอ** รองรับเครื่องชื่อซ้ำกัน
- แยกสถานะพร้อมรับ / ออนไลน์แต่รับไม่ได้ / ออฟไลน์ และตรวจซ้ำก่อนส่ง
- เลือกหลายไฟล์หรือโฟลเดอร์ (ส่งโฟลเดอร์เป็น ZIP ไม่ลดคุณภาพ)
- ทำงานเบื้องหลัง หน้าต่างไม่ค้างระหว่างอ่านรายชื่อหรือส่งไฟล์
- หยุดส่งได้ ลองใหม่เฉพาะไฟล์ที่ล้มเหลว และจำปลายทางล่าสุด
- ประวัติการส่ง พร้อม IP และตั้งเวลา 5–240 นาทีต่อไฟล์
- บน Linux GNOME ใช้หน้าต่าง **Native GTK4 / Libadwaita** อัตโนมัติ (มี fallback เป็น Tk สำหรับระบบอื่น) พร้อมถอดรหัส Nautilus URI รองรับชื่อไฟล์ที่มี `%` และขึ้นบรรทัดใหม่

## ดาวน์โหลดพร้อมติดตั้ง

Windows ใช้ Setup.exe รุ่น 1.1.0 ส่วน Linux/macOS ใช้ ZIP รุ่น 1.0.0 ที่เผยแพร่ไว้ก่อนหน้า (หรือติดตั้งจาก source รุ่น 1.1.0 เพื่อใช้หน้าต่าง Native GNOME GTK4/Libadwaita) โดยแตก ZIP ก่อนติดตั้ง:

| ระบบ | ไฟล์ | วิธีติดตั้ง |
|---|---|---|
| Linux x64 | [Send-to-device-linux-x64.zip](https://github.com/n0ngXarm/Send-to-device/releases/download/v1.0.0/Send-to-device-linux-x64.zip) | `sh install-linux.sh` |
| Windows x64 | [Setup.exe 1.1.0](https://github.com/n0ngXarm/Send-to-device/releases/download/v1.1.0/SendToDevice-1.1.0-windows-x64-setup.exe) | เปิด Setup.exe |
| macOS Apple Silicon | [Send-to-device-macos-arm64.zip](https://github.com/n0ngXarm/Send-to-device/releases/download/v1.0.0/Send-to-device-macos-arm64.zip) | เปิด `install-macos.command` |
| macOS Intel | [Send-to-device-macos-x64.zip](https://github.com/n0ngXarm/Send-to-device/releases/download/v1.0.0/Send-to-device-macos-x64.zip) | เปิด `install-macos.command` |

ไฟล์ release รวม Python/Tk ไว้แล้ว **ไม่ต้องติดตั้ง Python เพิ่ม** แต่ต้องติดตั้ง [Tailscale](https://tailscale.com/download) และเข้าสู่ระบบบนทั้งสองเครื่อง เปิด Taildrop / Send Files ตามนโยบาย tailnet ของคุณก่อน

ตัวติดตั้งลงเฉพาะบัญชีผู้ใช้ ไม่ต้องใช้ sudo/Administrator ไม่แก้ firewall หรือสิทธิ์ Tailscale รองรับ Linux glibc 2.35+ แบบ desktop (X11 หรือ XWayland), Windows 10/11 และ macOS รุ่นที่ Python/Tk กับ Tailscale รองรับ โปรดดูผล CI ของรุ่นนั้นสำหรับ OS ที่ทดสอบจริง

Windows และ macOS builds ยังไม่มีใบรับรอง publisher / Apple notarization ระบบอาจแสดงคำเตือน ดาวน์โหลดเฉพาะ release จาก repository นี้และตรวจสอบแหล่งที่มาก่อนอนุญาตเปิด บน macOS ใช้ System Settings → Privacy & Security → Open Anyway หากถูก Gatekeeper บล็อก ไม่จำเป็นต้องปิดระบบความปลอดภัยทั้งเครื่อง

## ใช้งาน

1. เปิด **Send to Device** จากเมนูแอป
2. เพิ่มไฟล์/โฟลเดอร์ หรือส่ง path จาก command line
3. เลือกเครื่องที่พร้อมรับ ตรวจชื่อและ IP แล้วกด **ส่งไฟล์**

Linux: Nautilus → คลิกขวา → Scripts → **Send-to-Device** (แทนที่สคริปต์เก่า `Send-to-Android` ให้อัตโนมัติ)

Windows: คลิกขวาไฟล์ → Show more options → Send to → **Send to Device** หรือเปิดจาก Start Menu

macOS: เปิด `~/Applications/Send to Device.app` แล้วเลือกไฟล์ในแอป (ไม่มี Finder Quick Action ในรุ่นนี้)

แถบความคืบหน้าแสดง **จำนวนรายการที่ส่งสำเร็จ** ไม่ใช่เปอร์เซ็นต์ไบต์ของไฟล์ปัจจุบัน คงหน้าต่างไว้จนส่งเสร็จ การหยุดส่งไม่ลบไฟล์ที่ถึงปลายทางแล้ว เมื่อ retry โปรแกรมไม่ส่งไฟล์ก่อนหน้าที่สำเร็จไปซ้ำ

## ไฟล์อยู่ไหนที่ปลายทาง

- Android: ตรวจการแจ้งเตือน / Downloads / โฟลเดอร์รับที่ตั้งในแอป Tailscale
- Windows, macOS: ตรวจ Downloads หรือการตั้งค่ารับของ Tailscale
- Linux: ใช้ตัวรับอัตโนมัติที่ตั้งไว้ หรือรัน `tailscale file get /path/to/receive` (อาจต้องใช้ sudo ตามสิทธิ์)

“ส่งสำเร็จ” หมายถึง Tailscale ปลายทางรับแล้ว ไม่ได้หมายถึงผู้รับเปิดไฟล์ และแอปนี้ไม่ได้ติดตั้งตัวรับอัตโนมัติให้เครื่องอื่น

Taildrop ใช้กับเครื่องของเจ้าของเดียวกัน ลิงก์แชร์เครื่องเพื่อนไม่ทำให้ส่ง Taildrop ให้เพื่อนได้ รุ่นนี้ไม่มี SSH/SFTP และไม่แสดงเครื่องเพื่อนเป็นปลายทางของตัวเอง

อ้างอิง: [เอกสาร Taildrop](https://tailscale.com/docs/features/taildrop)

## ติดตั้งจาก source

ต้องมี Python 3.10+ พร้อม Tk ไม่มี pip dependency สำหรับรันแอป:

```sh
git clone https://github.com/n0ngXarm/Send-to-device.git
cd Send-to-device
python3 installer.py --install
```

- Linux Debian/Ubuntu: `sudo apt install python3 python3-tk`; Fedora: `sudo dnf install python3 python3-tkinter`
- Windows: Python จาก python.org เลือก Tcl/Tk และ Python launcher จากนั้นเปิด `install-windows.cmd`
- macOS: Python จาก python.org ที่มี Tk แล้วเปิด `install-macos.command`

ทดสอบแบบยังไม่ติดตั้ง: `python3 app.py` หรือ `python3 app.py /path/to/file`

## อัปเดต / ถอนการติดตั้ง

ปิดแอปก่อนติดตั้งรุ่นใหม่ ตัวติดตั้งจะอัปเดตไฟล์แอปและคงข้อมูลผู้ใช้ไว้

Source checkout: `python3 installer.py --uninstall` (Windows ใช้ `py -3`)

Bundled download: เรียก executable ใน **โฟลเดอร์ที่แตก ZIP ไว้** พร้อม `--uninstall`:

- Linux: `./SendToDevice/SendToDevice --uninstall`
- Windows: `SendToDevice\SendToDevice.exe --uninstall`
- macOS: `"./Send to Device.app/Contents/MacOS/SendToDevice" --uninstall`

อย่ารันถอนการติดตั้งจาก executable ที่อยู่ในโฟลเดอร์ติดตั้งเองบน Windows เพราะระบบอาจล็อกไฟล์นั้นอยู่

เก็บ settings, history และ `last-transfer.log` แยกจากแอป (ไม่ถูกลบเมื่อ uninstall):

- Linux: `$XDG_STATE_HOME/send-to-device` หรือ `~/.local/state/send-to-device`
- Windows: `%LOCALAPPDATA%\SendToDevice\state`
- macOS: `~/Library/Application Support/SendToDevice/state`

ประวัติและ log อาจมีชื่อไฟล์และ IP ส่วนตัว จัดเก็บเฉพาะเครื่อง ไม่อัปโหลดเข้า GitHub อัตโนมัติ

## ทดสอบและ build

```sh
python3 -m unittest discover -s tests -v
python3 tests/gui_smoke.py  # ต้องมี desktop; Linux headless ใช้ xvfb-run -a
python3 -m pip install pyinstaller==6.20.0
python3 -m PyInstaller --clean --windowed --onedir --name SendToDevice app.py
```

GitHub Actions ทดสอบและ build แบบ native บน Linux, Windows, macOS ARM/Intel ทุก push บน main เมื่อ push tag `v*` จะสร้าง release ZIP หลังทุก platform ผ่านแล้ว ไม่มีการส่งไฟล์จริงระหว่าง CI

## ชุดโปรแกรมออฟไลน์ฟรีจาก n0ngXarm (Desktop Suite)

| โปรแกรม | ความสามารถหลัก | แพลตฟอร์ม |
| --- | --- | --- |
| **[FILE-to-file](https://github.com/n0ngXarm/FILE-to-file)** | แปลงไฟล์รูปภาพ, PDF, เอกสาร Office, วิดีโอ, เสียง และ GIF ออฟไลน์ 100% | Linux · Windows |
| **[GETEdit](https://github.com/n0ngXarm/GETEdit)** | จัดหน้า PDF, แก้ไข/พิมพ์ข้อความทับ และรวมเอกสารหลายรูปแบบ | Linux · Windows |
| **[Allzip](https://github.com/n0ngXarm/Allzip)** | บีบอัดไฟล์และโฟลเดอร์เป็น ZIP เต็มสปีดทุกคอร์ใน 1 คลิก | Linux · Windows |
| **[Send-to-device](https://github.com/n0ngXarm/Send-to-device)** | ส่งไฟล์และโฟลเดอร์ระหว่างอุปกรณ์ของคุณผ่าน Tailscale Taildrop | Linux · Windows · macOS |

## สนับสนุนผู้พัฒนา / Support & Donation

โปรเจกต์นี้เปิดให้ใช้งาน **ฟรี 100% (Open Source)** ภายใต้สัญญาอนุญาต MIT  
หากแอปนี้ช่วยให้คุณส่งไฟล์ระหว่างเครื่องได้สะดวกและรวดเร็วขึ้น สามารถร่วมสนับสนุนผู้พัฒนาได้ครับ:

<details>
<summary><b>สแกนผ่าน PromptPay QR (คลิกเพื่อดู QR Code)</b></summary>
<br>
<p><i>สแกนผ่านแอปธนาคารไทยได้ทุกธนาคาร (เงินเข้าบัญชีผู้พัฒนาโดยตรง 0% ค่าธรรมเนียม):</i></p>
<p align="left">
  <img src="assets/promptpay.jpeg" alt="PromptPay QR Code" width="220">
</p>
</details>

<br>

<details>
<summary><b>ช่องทางสนับสนุนสากล (Ko-fi / Buy Me a Coffee)</b></summary>
<br>
<p align="left">
  <a href="https://ko-fi.com/n0ngXarm">
    <img src="https://ko-fi.com/img/githubbutton_sm.svg" alt="ko-fi" height="34">
  </a>
  &nbsp;&nbsp;
  <a href="https://buymeacoffee.com/n0ngXarm">
    <img src="https://img.buymeacoffee.com/button-api/?text=Buy me a coffee&slug=n0ngXarm&button_colour=FFDD00&font_colour=000000&font_family=Cookie&outline_colour=000000&coffee_colour=ffffff" height="34" alt="Buy Me A Coffee" />
  </a>
</p>
<ul>
  <li><b>Ko-fi:</b> <a href="https://ko-fi.com/n0ngXarm">ko-fi.com/n0ngXarm</a></li>
  <li><b>Buy Me a Coffee:</b> <a href="https://buymeacoffee.com/n0ngXarm">buymeacoffee.com/n0ngXarm</a></li>
  <li><b>GitHub Sponsor:</b> กดปุ่ม <b>Sponsor</b> ที่ด้านบนของ Repository ได้เลยครับ</li>
</ul>
</details>

## License

This project is licensed under the [MIT License](LICENSE).

## Windows 10/11 x64

[ดาวน์โหลด Send-to-device 1.1.0 Setup.exe](https://github.com/n0ngXarm/Send-to-device/releases/download/v1.1.0/SendToDevice-1.1.0-windows-x64-setup.exe) · [ผลและไฟล์ตรวจสอบ](https://github.com/n0ngXarm/Send-to-device/releases/tag/v1.1.0)

เปิด Setup.exe แล้วทำตามขั้นตอน ติดตั้งเฉพาะบัญชีผู้ใช้ มีทางลัด Start Menu และถอนติดตั้งผ่าน Settings → Apps ได้ ไม่ต้องลง Python หรือ Node.js เอง

ตัวติดตั้งผ่าน Windows CI: ติดตั้ง เปิดโปรแกรมจากพาธภาษาไทยและช่องว่าง ติดตั้งซ้ำ ตรวจทางลัดและรายการถอนติดตั้ง แล้วถอนติดตั้งโดยคงไฟล์ตัวอย่างของผู้ใช้ไว้ อ่านรายละเอียดและข้อจำกัดใน [docs/WINDOWS_INSTALLER.md](docs/WINDOWS_INSTALLER.md) การทดสอบนี้ไม่ใช่การยืนยันบนเครื่อง Windows 10/11 ของผู้ใช้จริง

ไฟล์ยัง **ไม่มีลายเซ็นดิจิทัล** จึงอาจมี SmartScreen เตือน มี checksum และรายงานการสแกนในหน้า release โปรแกรมไม่เพิ่ม firewall exceptions, antivirus exclusions, services หรือ startup tasks

ต้องติดตั้งและลงชื่อเข้าใช้ Tailscale แยกต่างหาก มีทางลัด Send To สำหรับส่งไฟล์เข้าโปรแกรม การทดสอบ CI ปิด discovery และไม่ได้ส่งไฟล์ไปอุปกรณ์จริง

## Agent instructions

Read [AGENTS.md](AGENTS.md), PROJECT_PROGRESS.md and the project skill under `.agents/skills/` before maintenance. These are repository-local instructions; no global installation is needed.
