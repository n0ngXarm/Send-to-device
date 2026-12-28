#!/usr/bin/env python3
import os
import sys
from urllib.parse import unquote_to_bytes


def nautilus_paths():
    uris = [uri for uri in os.environ.get('NAUTILUS_SCRIPT_SELECTED_URIS', '').split('\n') if uri]
    if uris and all(uri.startswith('file:///') for uri in uris):
        # Encoded URIs also preserve line breaks and literal percent signs within a file name.
        return [os.fsdecode(unquote_to_bytes(uri.removeprefix('file://'))) for uri in uris]
    return [path for path in os.environ.get('NAUTILUS_SCRIPT_SELECTED_FILE_PATHS', '').split('\n') if path]


if __name__ == '__main__':
    try:
        # GIO can interpret literal percent signs in Nautilus' script arguments.
        selected_paths = nautilus_paths()
        arguments = [] if selected_paths else sys.argv[1:]
        if '--smoke-test' in arguments:
            import tempfile
            import tkinter as tk
            from pathlib import Path
            from send_to_device import core
            from send_to_device.gui import App
            with tempfile.TemporaryDirectory() as directory:
                root = tk.Tk()
                App(root, state=core.State(Path(directory)), autoload=False)
                root.after(300, root.destroy)
                root.mainloop()
            sys.exit(0)
        if '--install' in arguments or '--uninstall' in arguments:
            from installer import main
            main()
        else:
            from send_to_device.gui import main
            paths = selected_paths or arguments
            # Finder may pass a process-serial-number argument on older macOS.
            main([p for p in paths if not p.startswith('-psn_')])
    except Exception:
        import traceback
        from pathlib import Path
        destination=os.environ.get('WINDOWS_APP_DIAGNOSTICS')
        if destination:
            Path(destination).write_text(traceback.format_exc(),encoding='utf-8')
            sys.exit(1)
        raise
