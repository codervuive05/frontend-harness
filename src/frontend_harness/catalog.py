"""Read bundled design examples and report their color-contrast pairs."""

import re

from .project import read_object


PAIRS = (
    ("text", "canvas"), ("text", "surface"),
    ("muted", "canvas"), ("muted", "surface"), ("action_text", "action"),
)


def luminance(color: str) -> float:
    if not re.fullmatch(r"#[0-9a-fA-F]{6}", color):
        raise ValueError(f"expected a six-digit hex color: {color}")
    channels = [int(color[index:index + 2], 16) / 255 for index in (1, 3, 5)]
    linear = [
        value / 12.92 if value <= 0.04045 else ((value + 0.055) / 1.055) ** 2.4
        for value in channels
    ]
    return sum(value * weight for value, weight in zip(linear, (0.2126, 0.7152, 0.0722)))


def catalog(skill_directory, surface=None) -> dict:
    source = read_object(skill_directory / "data" / "design-directions.json")
    results = []
    for direction in source["directions"]:
        if surface is not None and direction["surface"] != surface:
            continue
        palette = direction["palette"]
        pairs = []
        for foreground, background in PAIRS:
            dark, light = sorted((luminance(palette[foreground]), luminance(palette[background])))
            ratio = (light + 0.05) / (dark + 0.05)
            pairs.append({
                "foreground": foreground, "background": background,
                "ratio": round(ratio, 2), "meets_4_5": ratio >= 4.5,
            })
        results.append({
            **direction,
            "font_sources": {
                name: source["fonts"][name] for name in dict.fromkeys(direction["typography"].values())
            },
            "text_contrast": pairs,
        })
    return {"surface": surface, "examples": results}
