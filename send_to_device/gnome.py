"""Native GNOME window for Taildrop."""
from datetime import datetime
import threading
from pathlib import Path

import gi
gi.require_version('Gtk', '4.0')
gi.require_version('Adw', '1')
from gi.repository import Adw, Gdk, Gio, GLib, Gtk
from . import core


def icon_badge(name, color):
    image = Gtk.Image(icon_name=name, pixel_size=20, valign=Gtk.Align.CENTER)
    image.add_css_class('transfer-icon')
    image.add_css_class(color)
    return image


def file_badge(path):
    if path.is_dir():
        return icon_badge('folder-symbolic', 'amber')
    file_type, _ = Gio.content_type_guess(path.name, None)
    image = icon_badge('text-x-generic-symbolic', 'violet')
    image.set_from_gicon(Gio.content_type_get_symbolic_icon(file_type))
    return image


def button(icon, tip, action):
    widget = Gtk.Button(icon_name=icon, tooltip_text=tip)
    widget.set_valign(Gtk.Align.CENTER)
    widget.set_size_request(36, 36)
    widget.connect('clicked', lambda _: action())
    return widget


class Window(Adw.ApplicationWindow):
    def __init__(self, app, paths, state=None, discover=True):
        super().__init__(application=app, title='Send to Device', default_width=670, default_height=680)
        self.state = state or core.State()
        self.prefs = self.state.settings()
        self.paths = list(dict.fromkeys(Path(p).absolute() for p in paths))
        self.devices = []
        self.selected = self.prefs['last_target']
        self.busy = False
        self.closing = False
        self.cancel = threading.Event()
        shell = Adw.ToolbarView()
        self.set_content(shell)
        bar = Adw.HeaderBar()
        shell.add_top_bar(bar)
        bar.pack_end(button('preferences-system-symbolic', 'ตั้งค่าและวิธีรับไฟล์', self.settings))
        bar.pack_end(button('document-open-recent-symbolic', 'ประวัติการส่ง', self.history))
        scroll = Gtk.ScrolledWindow(hscrollbar_policy=Gtk.PolicyType.NEVER)
        shell.set_content(scroll)
        clamp = Adw.Clamp(maximum_size=680)
        scroll.set_child(clamp)
        self.body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=22,
                            margin_top=18, margin_bottom=18, margin_start=20, margin_end=20)
        clamp.set_child(self.body)
        self.files = self.group('ไฟล์ที่จะส่ง')
        self.files.set_header_suffix(button('edit-clear-all-symbolic', 'ล้างรายการไฟล์', self.clear))
        self.file_rows = []
        self.targets = self.group('เครื่องปลายทาง')
        self.reload = button('view-refresh-symbolic', 'ค้นหาเครื่องอีกครั้ง', self.refresh)
        self.targets.set_header_suffix(self.reload)
        self.device_rows = []
        footer = Gtk.Box(spacing=12, margin_top=10, margin_bottom=10, margin_start=20, margin_end=20)
        shell.add_bottom_bar(footer)
        self.status = Gtk.Label(label='พร้อมใช้งาน', hexpand=True, xalign=0, wrap=True)
        self.spinner = Gtk.Spinner()
        footer.append(self.spinner)
        footer.append(self.status)
        self.stop = button('process-stop-symbolic', 'หยุดส่ง', self.request_stop)
        footer.append(self.stop)
        self.submit = Gtk.Button(label='ส่งไฟล์')
        self.submit.add_css_class('suggested-action')
        self.submit.add_css_class('pill')
        self.submit.connect('clicked', lambda _: self.send())
        footer.append(self.submit)
        self.render_files()
        self.render_devices()
        self.connect('close-request', self.close_requested)
        if discover:
            self.refresh()

    def group(self, title):
        group = Adw.PreferencesGroup(title=title)
        self.body.append(group)
        return group

    def render_files(self):
        for row in self.file_rows:
            self.files.remove(row)
        self.file_rows.clear()
        for path in self.paths:
            row = Adw.ActionRow(title=path.name or str(path), subtitle=str(path.parent), use_markup=False)
            row.add_prefix(file_badge(path))
            row.add_suffix(button('folder-open-symbolic', 'เปิดตำแหน่งไฟล์', lambda p=path: self.open_folder(p.parent)))
            row.add_suffix(button('list-remove-symbolic', 'นำออก', lambda p=path: self.remove(p)))
            row.set_size_request(-1, 66)
            row.set_title_lines(1)
            row.set_subtitle_lines(1)
            self.files.add(row)
            self.file_rows.append(row)
        row = Adw.ActionRow(title='เพิ่มไฟล์', activatable=True)
        row.add_prefix(icon_badge('list-add-symbolic', 'blue'))
        row.connect('activated', lambda _: self.choose(False))
        row.add_suffix(button('folder-new-symbolic', 'เพิ่มโฟลเดอร์', lambda: self.choose(True)))
        row.set_size_request(-1, 66)
        self.files.add(row)
        self.file_rows.append(row)
        self.controls()

    def open_folder(self, path):
        try:
            Gio.AppInfo.launch_default_for_uri(path.as_uri(), None)
        except GLib.Error as exc:
            self.set_status(str(exc), 'error')

    def remove(self, path):
        self.paths.remove(path)
        self.render_files()

    def clear(self):
        self.paths.clear()
        self.render_files()

    def choose(self, folder):
        dialog = Gtk.FileChooserNative.new('เพิ่มโฟลเดอร์' if folder else 'เพิ่มไฟล์', self,
            Gtk.FileChooserAction.SELECT_FOLDER if folder else Gtk.FileChooserAction.OPEN, 'เพิ่ม', 'ยกเลิก')
        dialog.set_select_multiple(True)

        def response(widget, result):
            if result == Gtk.ResponseType.ACCEPT:
                for item in widget.get_files():
                    if item.get_path():
                        path = Path(item.get_path()).absolute()
                        if path not in self.paths:
                            self.paths.append(path)
                self.render_files()
            widget.destroy()
        dialog.connect('response', response)
        dialog.show()

    def refresh(self):
        self.reload.set_sensitive(False)
        self.targets.set_description('กำลังค้นหาเครื่องใน Tailscale…')

        def worker():
            try:
                rows = core.discover(core.find_tailscale())
                error = ''
            except Exception as exc:
                rows, error = [], str(exc)
            GLib.idle_add(self.discovered, rows, error)
        threading.Thread(target=worker, daemon=True).start()

    def discovered(self, rows, error):
        self.devices = rows
        self.reload.set_sensitive(True)
        self.render_devices()
        if error:
            self.targets.set_description(error)

    def render_devices(self):
        for row in self.device_rows:
            self.targets.remove(row)
        self.device_rows.clear()
        visible = sorted((r for r in self.devices if r['ready'] or not self.prefs['ready_only']),
                         key=lambda r: (not r['ready'], r['name'].casefold()))
        self.targets.set_description(None if visible else 'ยังไม่พบเครื่องปลายทาง')
        for device in visible:
            ip = device['ip']
            status = 'พร้อมรับ' if device['ready'] else ('ออนไลน์ · ยังรับไม่ได้' if device['online'] else 'ออฟไลน์')
            row = Adw.ActionRow(title=device['name'], subtitle=f"{device['os']} · {ip}", use_markup=False)
            mobile = device['os'] in ('android', 'ios')
            row.add_prefix(icon_badge('phone-symbolic' if mobile else 'computer-symbolic',
                                      'teal' if mobile else 'blue'))
            row.set_activatable(device['ready'])
            badge = Gtk.Label(label=status, width_chars=14, valign=Gtk.Align.CENTER)
            tone = 'success' if device['ready'] else ('warning' if device['online'] else 'dim-label')
            badge.set_css_classes(['device-status', tone])
            row.add_suffix(badge)
            check = Gtk.Image(icon_name='object-select-symbolic', pixel_size=16)
            check.set_opacity(float(ip == self.selected and device['ready']))
            row.add_suffix(check)
            row.connect('activated', lambda _, addr=ip: self.select(addr))
            row.set_size_request(-1, 66)
            row.set_title_lines(1)
            self.targets.add(row)
            self.device_rows.append(row)
        self.controls()

    def select(self, ip):
        self.selected = ip
        self.render_devices()

    def controls(self):
        ready = any(d['ip'] == self.selected and d['ready'] for d in self.devices)
        self.submit.set_sensitive(bool(self.paths and ready and not self.busy))
        self.stop.set_visible(self.busy)
        self.spinner.set_visible(self.busy)
        self.spinner.set_spinning(self.busy)
        self.body.set_sensitive(not self.busy)

    def history(self):
        dialog = Adw.Dialog(title='ประวัติการส่ง', content_width=460, content_height=470)
        view = Adw.ToolbarView()
        dialog.set_child(view)
        header = Adw.HeaderBar()
        header.pack_start(button('folder-open-symbolic', 'เปิดโฟลเดอร์บันทึก',
                                 lambda: self.open_folder(self.state.root)))
        view.add_top_bar(header)

        entries = self.state.history()
        if entries:
            scroll = Gtk.ScrolledWindow(hscrollbar_policy=Gtk.PolicyType.NEVER)
            view.set_content(scroll)
            body = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=16,
                           margin_top=12, margin_bottom=20, margin_start=16, margin_end=16)
            scroll.set_child(body)
            groups = {}
            for entry in entries:
                try:
                    when = datetime.fromisoformat(entry['time']).astimezone()
                    day, clock = when.strftime('%d/%m/%Y'), when.strftime('%H:%M')
                except (TypeError, ValueError, OverflowError):
                    day, clock = 'ไม่ทราบวันที่', ''
                if day not in groups:
                    groups[day] = Adw.PreferencesGroup(title=day)
                    body.append(groups[day])
                count = f"{entry['sent']}/{entry['total']} ไฟล์"
                row = Adw.ActionRow(title=str(entry['target']), title_lines=1, use_markup=False,
                                    subtitle=' · '.join(filter(None, (clock, count))))
                result = str(entry['result'])
                label = Gtk.Label(label=result, valign=Gtk.Align.CENTER)
                label.add_css_class({'สำเร็จ': 'success', 'ยกเลิก': 'warning'}.get(result, 'error'))
                row.add_suffix(label)
                groups[day].add(row)
        else:
            view.set_content(Adw.StatusPage(title='ยังไม่มีประวัติการส่ง',
                                            icon_name='document-open-recent-symbolic'))
        dialog.present(self)

    def settings(self):
        dialog = Adw.Dialog(title='ตั้งค่าการส่งไฟล์', content_width=460, follows_content_size=True)
        view = Adw.ToolbarView()
        view.set_size_request(460, 385)
        dialog.set_child(view)
        view.add_top_bar(Adw.HeaderBar())
        scroll = Gtk.ScrolledWindow(hscrollbar_policy=Gtk.PolicyType.NEVER,
                                    propagate_natural_height=True)
        view.set_content(scroll)
        overlay = Adw.ToastOverlay()
        scroll.set_child(overlay)
        page = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=16, margin_start=16,
                       margin_end=16, margin_top=12, margin_bottom=16)
        overlay.set_child(page)
        group = Adw.PreferencesGroup(title='การส่งไฟล์')
        page.append(group)
        ready = Adw.SwitchRow(title='แสดงเฉพาะเครื่องพร้อมรับ', active=self.prefs['ready_only'])
        group.add(ready)
        choices = (5, 15, 30, 60, 120, 240)
        selected_timeout = (choices.index(self.prefs['timeout_minutes'])
                            if self.prefs['timeout_minutes'] in choices else choices.index(30))
        minutes = Adw.ComboRow(title='เวลาสูงสุดต่อไฟล์',
                               model=Gtk.StringList.new([f'{n} นาที' for n in choices]),
                               selected=selected_timeout)
        group.add(minutes)
        help_group = Adw.PreferencesGroup()
        page.append(help_group)
        guide = Adw.ExpanderRow(title='วิธีรับไฟล์')
        help_group.add(guide)
        for platform, hint in (
            ('Android', 'เปิดการแจ้งเตือนจาก Tailscale'),
            ('Windows / macOS', 'ดูโฟลเดอร์ Downloads หรือโฟลเดอร์รับไฟล์ที่ตั้งไว้'),
            ('Linux', 'ใช้ตัวรับไฟล์ที่ตั้งไว้ หรือรัน tailscale file get . ในโฟลเดอร์ที่ต้องการ'),
        ):
            guide.add_row(Adw.ActionRow(title=platform, subtitle=hint))

        def save(widget, prop):
            updated = dict(self.prefs, ready_only=ready.get_active(),
                           timeout_minutes=choices[minutes.get_selected()])
            try:
                self.state.save(updated)
            except OSError as exc:
                with widget.handler_block(handlers[widget]):
                    ready.set_active(self.prefs['ready_only'])
                    fallback_idx = (choices.index(self.prefs['timeout_minutes'])
                                    if self.prefs['timeout_minutes'] in choices else choices.index(30))
                    minutes.set_selected(fallback_idx)
                overlay.add_toast(Adw.Toast(title=f'บันทึกไม่ได้ · {exc}'))
                return
            self.prefs = updated
            self.render_devices()

        handlers = {ready: ready.connect('notify::active', save),
                    minutes: minutes.connect('notify::selected', save)}
        dialog.present(self)

    def close_requested(self, _):
        if self.busy:
            self.confirm('หยุดส่งและปิดหน้าต่าง?', self.stop_and_close)
        return self.busy

    def request_stop(self):
        self.cancel.set()
        self.set_status('กำลังหยุดส่ง…', 'warning')

    def set_status(self, message, tone):
        self.status.set_css_classes([tone])
        self.status.set_label(message)

    def stop_and_close(self, yes):
        if yes:
            self.closing = True
            self.cancel.set()

    def confirm(self, title, answer):
        dialog = Adw.AlertDialog(heading=title)
        dialog.add_response('no', 'ยกเลิก')
        dialog.add_response('yes', 'ตกลง')
        dialog.connect('response', lambda _, key: answer(key == 'yes'))
        dialog.present(self)

    def send(self):
        target = next((d for d in self.devices if d['ip'] == self.selected and d['ready']), None)
        if self.busy or not target:
            return
        paths = self.paths.copy()
        try:
            core.validate(paths)
        except ValueError as exc:
            self.set_status(str(exc), 'error')
            return
        self.busy = True
        self.cancel.clear()
        self.controls()
        self.set_status('กำลังส่ง…', 'accent')

        def retry(name, code, sent):
            answered = threading.Event()
            decision = []
            def respond(yes):
                decision.append(yes)
                answered.set()
            GLib.idle_add(self.confirm, f'ส่ง {name} ไม่สำเร็จ ลองอีกครั้ง?', respond)
            while not answered.wait(.15):
                core.check_cancel(self.cancel)
            return decision[0]

        def worker():
            try:
                sent, outcome = core.transfer(core.find_tailscale(), paths, target, self.state, self.cancel,
                    lambda count, msg: GLib.idle_add(self.progress, f'{msg} · {count}/{len(paths)}'), retry)
                tone = {'สำเร็จ': 'success', 'ยกเลิก': 'warning'}.get(outcome, 'error')
                msg = f"{outcome} · {sent}/{len(paths)} → {target['name']}"
            except Exception as exc:
                msg, tone = str(exc), 'error'
            GLib.idle_add(self.finished, msg, tone)
        threading.Thread(target=worker, daemon=True).start()

    def progress(self, msg):
        if not self.cancel.is_set():
            self.set_status(msg, 'accent')

    def finished(self, msg, tone):
        self.busy = False
        self.prefs = self.state.settings()
        self.set_status(msg, tone)
        self.controls()
        if self.closing:
            self.close()


def run(paths):
    app = Adw.Application(application_id='io.github.n0ngxarm.SendToDevice', flags=Gio.ApplicationFlags.NON_UNIQUE)
    def apply_style(_):
        css = Gtk.CssProvider()
        css.load_from_data(b"""
            .device-status { border-radius: 14px; padding: 3px 7px; background: alpha(currentColor, 0.11); }
            .transfer-icon { min-width: 20px; min-height: 20px; padding: 7px; border-radius: 10px; }
            .transfer-icon.amber { color: var(--orange-color); background: alpha(var(--orange-color), 0.14); }
            .transfer-icon.violet { color: var(--purple-color); background: alpha(var(--purple-color), 0.14); }
            .transfer-icon.teal { color: var(--teal-color); background: alpha(var(--teal-color), 0.14); }
            .transfer-icon.blue { color: var(--blue-color); background: alpha(var(--blue-color), 0.14); }
        """)
        Gtk.StyleContext.add_provider_for_display(Gdk.Display.get_default(), css,
                                                  Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION)
    app.connect('startup', apply_style)
    app.connect('activate', lambda application: Window(application, paths).present())
    return app.run([])
