import unittest

from tools.testing.dump.dump_ids import ordered, parse


class DumpIdsTests(unittest.TestCase):
    """Class DumpIds behaves correctly"""

    def test_parse_reads_each_printed_value_under_its_kind(self) -> None:
        log = '[x]: PACKDUMP|item|"a:b"\nnoise\n[x]: PACKDUMP|spell|{"id": "a:c"}\n[x]: PACKDUMP|done|true\n'
        self.assertEqual(parse(log), {'item': ['a:b'], 'spell': [{'id': 'a:c'}], 'done': [True]})

    def test_parse_raises_when_the_script_did_not_finish(self) -> None:
        with self.assertRaises(ValueError):
            parse('[x]: PACKDUMP|item|"a:b"\n')

    def test_ordered_puts_the_plain_entry_of_an_item_last(self) -> None:
        plain, variant = {'item': 'a:b', 'emc': 1}, {'item': 'a:b', 'data': {}, 'emc': 2}
        self.assertEqual(ordered([plain, variant]), [variant, plain])


if __name__ == '__main__':
    unittest.main()
