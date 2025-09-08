# tests.py

import unittest
from functions.get_files_info import get_files_info
from functions.get_file_content import get_file_content
from functions.write_file import write_file
from functions.run_python_file import run_python_file


class TestGetFilesInfo(unittest.TestCase):
    def test_get_files_info_1(self):
        result = get_files_info("calculator", ".")
        self.assertRegex(result, r"- main.py: file_size=\d+ bytes, is_dir=False")
        self.assertRegex(result, r"- pkg: file_size=\d+ bytes, is_dir=True")
        self.assertRegex(result, r"- tests.py: file_size=\d+ bytes, is_dir=False")

    def test_get_files_info_2(self):
        result = get_files_info("calculator", "pkg")
        self.assertRegex(result, r"- calculator.py: file_size=\d+ bytes, is_dir=False")
        self.assertRegex(result, r"- render.py: file_size=\d+ bytes, is_dir=False")
        self.assertRegex(result, r"- __pycache__: file_size=\d+ bytes, is_dir=True")

    def test_get_files_info_invalid_1(self):
        result = get_files_info("calculator", "/bin")
        self.assertEqual(
            result,
            """\n\nError: Cannot list "/bin" as it is outside the permitted working directory"""
        )

    def test_get_files_info_invalid_2(self):
        result = get_files_info("calculator", "../")
        self.assertEqual(
            result,
            """\n\nError: Cannot list "../" as it is outside the permitted working directory"""
        )

    def test_get_file_content_1(self):
        result = get_file_content("calculator", "main.py")
        self.assertRegex(result, r"calculator = Calculator()")

    def test_get_file_content_2(self):
        result = get_file_content("calculator", "pkg/calculator.py")
        self.assertRegex(result, r'class Calculator:')

    def test_get_file_content_3(self):
        result = get_file_content("calculator", "/bin/cat")
        self.assertEqual(result, '\n\nError: Cannot read "/bin/cat" as it is outside the permitted working directory')

    def test_get_file_content_4(self):
        result = get_file_content("calculator", "pkg/does_not_exist.py")
        self.assertEqual(result, '\n\nError: File not found or is not a regular file: "pkg/does_not_exist.py"')

    def test_write_file_1(self):
        result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
        self.assertRegex(result, r'Successfully wrote to')
        # print(result)

    def test_write_file_2(self):
        result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
        self.assertRegex(result, r'Successfully wrote to')
        # print(result)

    def test_write_file_3(self):
        result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
        self.assertRegex(result, r'outside the permitted working directory')
        # print(result)

    def test_run_python_file_1(self):
        result = run_python_file("calculator", "main.py")
        self.assertRegex(result, r"Usage:")
        # print(result)

    def test_run_python_file_2(self):
        result = run_python_file("calculator", "main.py", ["3 + 5"])
        self.assertTrue("8" in result)
        # print(result)

    def test_run_python_file_3(self):
        result = run_python_file("calculator", "tests.py")
        self.assertRegex(result, r"Ran \d+ tests? in")
        # print(result)

    def test_run_python_file_4(self):
        result = run_python_file("calculator", "../main.py")
        self.assertRegex(result, r'Cannot execute "../main.py" as it is outside')
        # print(result)

    def test_run_python_file_5(self):
        result = run_python_file("calculator", "nonexistent.py")
        self.assertRegex(result, r'File "nonexistent.py" not found')
        #  print(result)

if __name__ == "__main__":
    unittest.main()