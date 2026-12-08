from pathlib import Path
import unittest


ROOT = Path(__file__).resolve().parents[1]
SOURCE = (ROOT / "mods" / "taskbar-iphone-duo-status.wh.cpp").read_text(
    encoding="utf-8"
)
README = (ROOT / "README.md").read_text(encoding="utf-8")


class ReviewRegressionTests(unittest.TestCase):
    def test_monitor_thread_has_process_exit_safe_storage(self):
        self.assertIn("[[clang::no_destroy]] std::optional<std::thread>", SOURCE)
        self.assertNotIn("std::thread g_monitorThread;", SOURCE)

    def test_ui_refresh_does_not_queue_mod_code_on_dispatcher(self):
        self.assertNotIn("TryRunAsync", SOURCE)
        self.assertIn("RefreshMountedViewsOnTaskbarThread()", SOURCE)

    def test_all_xaml_delegates_are_revoked_before_releasing_view(self):
        self.assertIn("void UnmountView(DuoMountedView& view)", SOURCE)
        self.assertIn("toolTipOpenedToken", SOURCE)
        self.assertIn(".Opened(view.toolTipOpenedToken)", SOURCE)

    def test_native_properties_are_saved_before_restore(self):
        self.assertIn("struct SavedProperty", SOURCE)
        self.assertIn("SaveLocalValue", SOURCE)
        self.assertIn("RestoreLocalValue", SOURCE)
        self.assertIn("savedProperties", SOURCE)

    def test_symbol_hooks_declare_every_supported_module(self):
        expected = (
            "// SystemTray.dll, Taskbar.View.dll, ExplorerExtensions.dll\n"
            "    WindhawkUtils::SYMBOL_HOOK systemTrayHooks[] = {"
        )
        self.assertIn(expected, SOURCE)

    def test_published_documentation_defaults_to_english(self):
        self.assertIn("// @name:zh-CN ", SOURCE)
        self.assertIn("$name: Color style", SOURCE)
        self.assertIn("$name:zh-CN: 配色模式", SOURCE)
        self.assertNotIn("$name: 配色模式 / Color style", SOURCE)

    def test_readme_contains_a_screenshot(self):
        self.assertIn("![Taskbar icon]", README)

    def test_animation_and_visual_options_are_exposed(self):
        for setting in [
            "- animations: true",
            "- animationDuration: 220",
            "- ringThickness: \"2.0\"",
            "- trackOpacity: 22",
        ]:
            self.assertIn(setting, SOURCE)
        self.assertIn("- iconSize: 28", SOURCE)
        self.assertNotIn("showTooltip", SOURCE)
        self.assertNotIn("showNetwork", SOURCE)
        self.assertNotIn("showVolume", SOURCE)

    def test_animation_timer_is_stopped_and_revoked_on_unmount(self):
        self.assertIn("DispatcherTimer animationTimer", SOURCE)
        self.assertIn("StopViewAnimation(view)", SOURCE)
        self.assertIn("view.animationTimer.Tick(view.animationTickToken)", SOURCE)

    def test_animation_timer_restarts_for_each_new_transition(self):
        self.assertIn(
            "if (!view.animationTimer) {",
            SOURCE,
        )
        self.assertIn(
            "view.animationTimer = timer;\n    }\n    view.animationTimer.Start();",
            SOURCE,
        )

    def test_equal_animation_target_cancels_an_older_transition(self):
        self.assertIn(
            "} else if (AnimationTargetsEqual(\n"
            "                   view.currentArcRatio, view.currentVolumeOpacity,\n"
            "                   view.currentNetworkOpacity, targetArcRatio,\n"
            "                   targetVolumeOpacity, targetNetworkOpacity)) {\n"
            "        StopViewAnimation(view);",
            SOURCE,
        )

    def test_hover_requests_a_fresh_status_read_and_one_shot_animation(self):
        self.assertIn("pointerEnteredToken", SOURCE)
        self.assertIn("controlCenterButton.PointerEntered(", SOURCE)
        self.assertIn("forceAnimationOnNextUpdate = true", SOURCE)
        self.assertIn("RequestUiRefreshFromAnyThread();", SOURCE)
        self.assertIn(
            "button.PointerEntered(view.pointerEnteredToken)",
            SOURCE,
        )


if __name__ == "__main__":
    unittest.main()
