from io import BytesIO
import unittest

import pandas as pd

from csv_loader import load_csv


class LoadCSVTests(unittest.TestCase):
    def test_reads_uploaded_bytes(self):
        frame = load_csv(BytesIO(b'name,count\n"a,b",3\n'))
        self.assertEqual(frame.to_dict("records"), [{"name": "a,b", "count": 3}])

    def test_empty_upload(self):
        self.assertTrue(load_csv(BytesIO(b"")).empty)

    def test_header_only_keeps_columns(self):
        frame = load_csv(BytesIO(b"name,count\n"))
        self.assertTrue(frame.empty)
        self.assertEqual(list(frame.columns), ["name", "count"])

    def test_malformed_data_is_not_treated_as_empty(self):
        with self.assertRaises(pd.errors.ParserError):
            load_csv(BytesIO(b'name,count\n"unfinished,3\n'))
