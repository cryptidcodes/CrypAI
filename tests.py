# tests.py

import unittest
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content


class TestGetFilesInfo(unittest.TestCase):
    def test_get_files_info_1(self):
        result = get_files_info("calculator", ".")
        self.assertRegex(result, r"- main.py: file_size=\d+ bytes, is_dir=False")
        self.assertRegex(result, r"- pkg: file_size=\d+ bytes, is_dir=True")
        self.assertRegex(result, r"- tests.py: file_size=\d+ bytes, is_dir=False")
        print("\n", result)

    def test_get_files_info_2(self):
        result = get_files_info("calculator", "pkg")
        self.assertRegex(result, r"- calculator.py: file_size=\d+ bytes, is_dir=False")
        self.assertRegex(result, r"- render.py: file_size=\d+ bytes, is_dir=False")
        self.assertRegex(result, r"- __pycache__: file_size=\d+ bytes, is_dir=True")
        print("\n", result)

    def test_get_files_info_invalid_1(self):
        result = get_files_info("calculator", "/bin")
        self.assertEqual(
            result,
            """\n\nError: Cannot list "/bin" as it is outside the permitted working directory"""
        )
        print("\n", result)

    def test_get_files_info_invalid_2(self):
        result = get_files_info("calculator", "../")
        self.assertEqual(
            result,
            """\n\nError: Cannot list "../" as it is outside the permitted working directory"""
        )
        print("\n", result)

    def test_get_file_content_1(self):
        result = get_file_content("calculator", "main.py")
        self.assertRegex(result, r"calculator = Calculator()")
        print("\n", result)

    def test_get_file_content_2(self):
        result = get_file_content("calculator", "pkg/calculator.py")
        self.assertRegex(result, r'class Calculator:')
        print("\n", result)

    def test_get_file_content_3(self):
        result = get_file_content("calculator", "/bin/cat")
        self.assertEqual(result, '\n\nError: Cannot read "/bin/cat" as it is outside the permitted working directory')
        print("\n", result)

    def test_get_file_content_4(self):
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        self.assertEqual(result, '\n\nError: File not found or is not a regular file: "pkg/does_not_exist.py"')
        print("\n", result)

if __name__ == "__main__":
    unittest.main()