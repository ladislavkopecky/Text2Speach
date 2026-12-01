import unittest
from unittest.mock import patch

from kivy.clock import Clock
from kivy.lang import Builder

from tuner_ui import KV, RootUI


class StatusCopyTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        Builder.load_string(KV)

    def setUp(self):
        self.ui = RootUI()
        self.ui.size = (800, 600)
        self.ui.do_layout()
        Clock.tick()

    def test_button_copies_complete_current_status(self):
        messages = (
            "Chyba: začátek " + "dlouhá zpráva " * 100 + "\nkonec chyby",
            "Jiná zpráva",
        )
        with patch("tuner_ui.Clipboard.copy") as copy:
            for message in messages:
                self.ui.status = message
                self.ui.ids.copy_status_button.dispatch("on_release")
                copy.assert_called_with(message)
                self.assertEqual(self.ui.status, message)
            self.assertEqual(copy.call_count, len(messages))

    def test_long_status_stays_within_its_label(self):
        self.ui.status = "Chyba: začátek " + "dlouhá zpráva " * 100 + "konec"
        Clock.tick()
        label = self.ui.ids.status_label
        label.texture_update()
        button = self.ui.ids.copy_status_button
        self.assertLessEqual(label.texture_size[0], label.width)
        self.assertLessEqual(label.right, button.x)


if __name__ == "__main__":
    unittest.main()
