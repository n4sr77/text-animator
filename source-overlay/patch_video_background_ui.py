"""Harden the video-background UI bridge for mock/test app instances."""
from pathlib import Path

path = Path("text_animator/video_background_ui.py")
source = path.read_text(encoding="utf-8")
replacements = {
    'browse = ttk.Button(mode_row, text="Browse video…", command=lambda: _browse_video(app, app.batch_video_path_var))':
    'browse = ttk.Button(mode_row, text="Browse video…", command=lambda: _browse_video(app, app.batch_video_path_var, folder=app.batch_video_mode_var.get().strip().lower() == "random"))',
    '        result = old_single(self); result.update(_single(self)); return result':
    '        result = old_single(self)\n        if hasattr(self, "bg_video_path_var"): result.update(_single(self))\n        return result',
    '        result = old_settings(self); result.update(_batch(self)); return result':
    '        result = old_settings(self)\n        if hasattr(self, "batch_video_mode_var"): result.update(_batch(self))\n        return result',
    '        result = old_batch(self); result.update(_batch(self)); return result':
    '        result = old_batch(self)\n        if hasattr(self, "batch_video_mode_var"): result.update(_batch(self))\n        return result',
}
for old, new in replacements.items():
    if old in source:
        source = source.replace(old, new, 1)
    elif new not in source:
        raise RuntimeError(f"Expected UI integration anchor missing: {old}")
path.write_text(source, encoding="utf-8")
print("Video background picker and mock-safe settings bridge patched.")
