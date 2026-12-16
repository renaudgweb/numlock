import unittest
from unittest import mock

import numlock

PRESS = mock.call(numlock.VK_NUMLOCK, 0, numlock.KEYEVENTF_EXTENDEDKEY, 0)
RELEASE = mock.call(numlock.VK_NUMLOCK, 0, numlock.KEYEVENTF_EXTENDEDKEY | numlock.KEYEVENTF_KEYUP, 0)


class ParseArgsTest(unittest.TestCase):
    def test_default_interval(self):
        self.assertEqual(numlock.parse_args([]).interval, 120)

    def test_custom_interval(self):
        self.assertEqual(numlock.parse_args(["60"]).interval, 60)

    def test_invalid_interval_rejected(self):
        for bad in (["0"], ["-5"], ["abc"]):
            with self.subTest(argv=bad), mock.patch("sys.stderr"):
                with self.assertRaises(SystemExit) as cm:
                    numlock.parse_args(bad)
                self.assertEqual(cm.exception.code, 2)


@mock.patch("numlock.time.sleep")
@mock.patch("numlock.ctypes")  # ctypes.windll n'existe pas hors Windows
class PulseTest(unittest.TestCase):
    def test_pulse_sends_two_full_toggles(self, ctypes_mock, _sleep):
        numlock.pulse_num_lock()
        keybd_event = ctypes_mock.windll.user32.keybd_event
        self.assertEqual(keybd_event.call_args_list, [PRESS, RELEASE, PRESS, RELEASE])

    def test_interrupt_between_toggles_still_restores_state(self, ctypes_mock, sleep):
        sleep.side_effect = [None, KeyboardInterrupt, None]  # Ctrl+C pendant la pause de 0,5 s
        with self.assertRaises(KeyboardInterrupt):
            numlock.pulse_num_lock()
        keybd_event = ctypes_mock.windll.user32.keybd_event
        self.assertEqual(keybd_event.call_args_list, [PRESS, RELEASE, PRESS, RELEASE])

    def test_interrupt_while_key_down_still_releases(self, ctypes_mock, sleep):
        sleep.side_effect = KeyboardInterrupt
        with self.assertRaises(KeyboardInterrupt):
            numlock.toggle_num_lock()
        keybd_event = ctypes_mock.windll.user32.keybd_event
        self.assertEqual(keybd_event.call_args_list, [PRESS, RELEASE])


class MainTest(unittest.TestCase):
    def test_non_windows_exits_immediately(self):
        with mock.patch("numlock.sys.platform", "linux"), \
                mock.patch("numlock.simulate_activity") as simulate:
            with self.assertRaises(SystemExit) as cm:
                numlock.main([])
        self.assertIn("uniquement sous Windows", cm.exception.code)
        simulate.assert_not_called()

    def test_windows_runs_with_given_interval(self):
        with mock.patch("numlock.sys.platform", "win32"), \
                mock.patch("numlock.simulate_activity", side_effect=KeyboardInterrupt) as simulate, \
                mock.patch("builtins.print"):
            numlock.main(["30"])  # Ctrl+C est absorbé proprement
        simulate.assert_called_once_with(30)


if __name__ == "__main__":
    unittest.main()
