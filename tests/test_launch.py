import os
from pathlib import Path
import runpy
import sys
from types import ModuleType
import unittest
from unittest.mock import Mock, patch


class LaunchTests(unittest.TestCase):
    def launch(self, arguments, environment):
        gui = ModuleType('send_to_device.gui')
        gui.main = Mock()
        with patch.dict(os.environ, environment, clear=True), \
             patch.dict(sys.modules, {'send_to_device.gui': gui}), \
             patch.object(sys, 'argv', ['app.py', *arguments]):
            runpy.run_path(str(Path(__file__).resolve().parents[1] / 'app.py'), run_name='__main__')
        self.assertEqual(gui.main.call_count, 1)
        return gui.main.call_args.args[0]

    @unittest.skipUnless(sys.platform.startswith('linux'), 'Nautilus paths are Linux-specific')
    def test_nautilus_preserves_selected_paths_when_arguments_lose_percent(self):
        files = ['/tmp/project-final100%.pdf', '/tmp/ผลลัพธ์ 50%.pdf', '/tmp/line\nbreak.pdf']
        environment = {
            'NAUTILUS_SCRIPT_SELECTED_FILE_PATHS': '\n'.join(files) + '\n',
            'NAUTILUS_SCRIPT_SELECTED_URIS': '\n'.join(Path(path).as_uri() for path in files) + '\n',
        }
        arguments = ['project-final100pdf', 'ผลลัพธ์ 50pdf', 'line\nbreak.pdf']
        self.assertEqual(self.launch(arguments, environment), files)

    def test_nautilus_plain_paths_work_when_uri_list_is_missing(self):
        path = '/tmp/project-final100%.pdf'
        environment = {'NAUTILUS_SCRIPT_SELECTED_FILE_PATHS': path + '\n'}
        self.assertEqual(self.launch(['project-final100pdf'], environment), [path])

    def test_normal_launch_preserves_command_line_paths(self):
        path = 'project-final100.pdf'
        self.assertEqual(self.launch([path], {}), [path])
