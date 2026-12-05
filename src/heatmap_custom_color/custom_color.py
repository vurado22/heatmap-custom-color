# -*- coding: utf-8 -*-
#
# Heatmap Custom Color - user colour module
#
# Copyright (C) 2016-2022  Aristotelis P. (Glutanimate) <https://glutanimate.com/>
# Modifications Copyright (C) 2026-12-05 vurado22
#
# This program is free software can be redistributed and/or modified under the
# terms of the GNU Affero General Public License as published by the Free Software
# Foundation, either version 3 of the License, or (at your option) any later
# version, with the additions listed at the end of the accompanied LICENSE.txt
# file (Additional Terms under Section 7 of the AGPL).
#
# This program is distributed in the hope that it will be useful, but WITHOUT ANY
# WARRANTY; without even the implied warranty of MERCHANTABILITY or FITNESS FOR A
# PARTICULAR PURPOSE. See the GNU Affero General Public License for more details.
#
# NOTE: This program is subject to certain additional terms pursuant to Section 7
# of the GNU Affero General Public License; see LICENSE.txt.
#

# -*- coding: utf-8 -*-
#
# Локальное дополнение к аддону Review Heatmap (1771074083).
#
# Добавляет «пользовательский цвет»: один выбранный цвет превращается в
# 10-ступенчатую шкалу, из которой собираются CSS-правила для темы custom —
# как ячейки карты активности (.q11 ... .q20), так и цифры статистики
# (.rh-col11 ... .rh-col20). Отдельно можно перекрасить сами числа стрика.
#
# Review Heatmap Add-on for Anki
# Copyright (C) 2016-2022  Aristotelis P. <https://glutanimate.com/>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as
# published by the Free Software Foundation, either version 3 of the
# License, or (at your option) any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU Affero General Public License for more details.

"""Генерация палитры и CSS для пользовательского цвета"""

import colorsys

__all__ = ["DEFAULT_CUSTOM_COLOR", "STEPS", "normalize_hex", "color_ramp", "custom_css"]

# светлый вариант базового цвета и тёмный вариант, между ними растягивается шкала
_LIGHT_MIX = 0.42
_DARK_MIX = 0.34

DEFAULT_CUSTOM_COLOR = "#8cc665"
STEPS = 10

_HEX_CHARS = "0123456789abcdefABCDEF"


def _clamp(value: float) -> int:
    return max(0, min(255, int(round(value))))


def normalize_hex(value, fallback: str = DEFAULT_CUSTOM_COLOR) -> str:
    """Приводит цвет к виду #rrggbb; при мусоре на входе возвращает fallback."""
    text = str(value or "").strip().lstrip("#")
    if len(text) == 3 and all(c in _HEX_CHARS for c in text):
        text = "".join(c * 2 for c in text)
    if len(text) == 6 and all(c in _HEX_CHARS for c in text):
        return "#" + text.lower()
    return fallback


def _hex_to_rgb(color: str):
    color = normalize_hex(color)
    return tuple(int(color[i : i + 2], 16) for i in (1, 3, 5))


def _rgb_to_hex(rgb) -> str:
    return "#%02x%02x%02x" % tuple(_clamp(c) for c in rgb)


def _mix(rgb_a, rgb_b, amount: float):
    """amount == 0 -> полностью rgb_a, amount == 1 -> полностью rgb_b"""
    return tuple(a + (b - a) * amount for a, b in zip(rgb_a, rgb_b))


def color_ramp(color, steps=STEPS):
    """Шкала от светлого к тёмному с сохранением тона (растяжка по HSL)."""
    base = _hex_to_rgb(color)
    hue, light, sat = colorsys.rgb_to_hls(*[c / 255.0 for c in base])
    sat = max(sat, 0.40)
    top = min(0.92, light + _LIGHT_MIX)
    bottom = max(0.13, light - _DARK_MIX)
    if steps < 2:
        return [_rgb_to_hex(base)]
    ramp = []
    for i in range(steps):
        t = i / float(steps - 1)
        lum = top + (bottom - top) * t
        chrom = min(1.0, sat * (0.80 + 0.30 * t))
        rgb = colorsys.hls_to_rgb(hue, lum, chrom)
        ramp.append(_rgb_to_hex([c * 255.0 for c in rgb]))
    return ramp


def custom_css(color, steps: int = STEPS) -> str:
    """CSS-правила темы custom: карта активности + цифры статистики, день и ночь."""
    color = normalize_hex(color)
    day = color_ramp(color, steps)
    night = day[::-1]  # в ночном режиме порядок перевёрнут

    lines = [
        "/* тема custom: собрано из одного пользовательского цвета %s */" % color,
    ]
    for idx, shade in enumerate(day):
        lines.append(
            ".rh-theme-custom .cal-heatmap-container .q%d{fill: %s}" % (11 + idx, shade)
        )
    for idx, shade in enumerate(day):
        lines.append(".rh-theme-custom .rh-col%d{color: %s}" % (11 + idx, shade))
    for idx, shade in enumerate(night):
        lines.append(
            ".night_mode .rh-theme-custom .cal-heatmap-container .q%d{fill: %s}"
            % (11 + idx, shade)
        )
    for idx, shade in enumerate(night):
        lines.append(".night_mode .rh-theme-custom .rh-col%d{color: %s}" % (11 + idx, shade))
    return "\n".join(lines)


def streak_css(color) -> str:
    """Перекрашивает значения статистики (в т.ч. стрик) в выбранный цвет."""
    color = normalize_hex(color)
    return ".rh-container .streak .sstats{color: %s !important}" % color
