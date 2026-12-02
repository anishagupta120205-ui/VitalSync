"""VitalSync - Streamlit Dashboard Integration Tests
Module: tests.test_app

Verifies end-to-end Streamlit UI execution using AppTest:
1. Initial dashboard render completes without exceptions and records a baseline reading.
2. Stepping simulation advances sequence counters.
3. Switching to a critical scenario triggers a HIGH severity alert.
4. Resetting simulation restores baseline state cleanly.
"""

import os
import sys
import unittest
from streamlit.testing.v1 import AppTest

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

APP_PATH = os.path.join(PROJECT_ROOT, "app.py")


class TestStreamlitDashboard(unittest.TestCase):
    """Integration tests for the Streamlit dashboard application."""

    def test_initial_render_baseline(self):
        """Dashboard renders without errors and generates an initial baseline reading."""
        at = AppTest.from_file(APP_PATH, default_timeout=30)
        at.run()

        self.assertFalse(at.exception, f"Unexpected app exception: {at.exception}")
        self.assertEqual(at.session_state["monitoring_state"].total_readings_generated, 1)
        self.assertEqual(at.session_state["current_scenario_key"], "AUTO_REALTIME")

    def test_step_and_reset_controls(self):
        """Step (+1) button increments reading count and Reset restores count to 1."""
        at = AppTest.from_file(APP_PATH, default_timeout=30)
        at.run()

        step_btn = next(btn for btn in at.sidebar.button if "Step (+1)" in btn.label)
        step_btn.click().run()
        self.assertFalse(at.exception)
        self.assertEqual(at.session_state["monitoring_state"].total_readings_generated, 2)

        reset_btn = next(btn for btn in at.sidebar.button if "Reset All Data" in btn.label)
        reset_btn.click().run()
        self.assertFalse(at.exception)
        self.assertEqual(at.session_state["monitoring_state"].total_readings_generated, 1)
        self.assertEqual(at.session_state["current_scenario_key"], "AUTO_REALTIME")

    def test_critical_scenario_selection_flags_high_alert(self):
        """Selecting Stage 2 Hypertension scenario updates severity to HIGH."""
        at = AppTest.from_file(APP_PATH, default_timeout=30)
        at.run()

        scenario_box = next(sb for sb in at.sidebar.selectbox if sb.label == "Inject Scenario")
        scenario_box.select("UNUSUAL_BP_STAGE2").run()

        self.assertFalse(at.exception)
        latest_eval = at.session_state["monitoring_state"].latest_evaluation
        self.assertIsNotNone(latest_eval)
        self.assertEqual(latest_eval["severity"], "HIGH")


if __name__ == "__main__":
    unittest.main()
