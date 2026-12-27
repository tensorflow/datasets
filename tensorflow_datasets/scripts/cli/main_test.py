# coding=utf-8
# Copyright 2026 The TensorFlow Datasets Authors.
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

"""Tests for tensorflow_datasets.scripts.cli.main."""

import subprocess
import sys
import textwrap
from unittest import mock

from tensorflow_datasets.scripts.cli import main


def test_main():
  def _check_exit(status=0, message=None):
    del message
    assert status == 0  # Check argparse exit gracefully

  # Argparse call `sys.exit(0)` when `--version` is passed.
  with mock.patch('sys.exit', _check_exit):
    version_flag = '--version'
    main.main(main._parse_flags(['', version_flag]))


def test_version_without_optional_command_dependencies():
  # Start fresh because test collection has already imported the CLI.
  script = textwrap.dedent("""
      import sys
      sys.modules['apache_beam'] = None
      sys.modules['mlcroissant'] = None
      from tensorflow_datasets.scripts.cli import main
      main.launch_cli()
  """)
  result = subprocess.run(
      [sys.executable, '-c', script, '--version'],
      check=True,
      capture_output=True,
      text=True,
  )
  assert 'TensorFlow Datasets: ' in result.stdout
