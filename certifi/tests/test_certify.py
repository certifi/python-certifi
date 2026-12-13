import os
import subprocess
import sys
import unittest

import certifi


class TestCertifi(unittest.TestCase):
    def test_cabundle_exists(self) -> None:
        assert os.path.exists(certifi.where())

    def test_read_contents(self) -> None:
        content = certifi.contents()
        assert "-----BEGIN CERTIFICATE-----" in content

    def test_cli_contents(self) -> None:
        output = subprocess.check_output(
            [sys.executable, "-m", "certifi", "--contents"], text=True
        )
        assert output == certifi.contents()

    def test_py_typed_exists(self) -> None:
        assert os.path.exists(
            os.path.join(os.path.dirname(certifi.__file__), 'py.typed')
        )
