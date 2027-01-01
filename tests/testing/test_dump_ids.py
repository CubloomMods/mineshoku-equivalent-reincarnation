import unittest

from tools.testing.dump.dump_ids import parse


class DumpIdsTests(unittest.TestCase):
    """Class DumpIds behaves correctly"""

    def test_parse_reads_each_printed_value_under_its_kind(self) -> None:
        log = '[x]: PACKDUMP|item|"a:b"\nnoise\n[x]: PACKDUMP|spell|{"id": "a:c"}\n[x]: PACKDUMP|done|true\n'
        self.assertEqual(parse(log), {'item': ['a:b'], 'spell': [{'id': 'a:c'}], 'done': [True]})

    def test_parse_raises_when_the_script_did_not_finish(self) -> None:
        with self.assertRaises(ValueError):
            parse('[x]: PACKDUMP|item|"a:b"\n')


if __name__ == '__main__':
    unittest.main()
