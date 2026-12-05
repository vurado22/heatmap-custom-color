# -*- coding: utf-8 -*-

# Review Heatmap Add-on for Anki
#
# Copyright (C) 2016-2022  Aristotelis P. <https//glutanimate.com/>
#
# This program is free software: you can redistribute it and/or modify
# it under the terms of the GNU Affero General Public License as
# published by the Free Software Foundation, either version 3 of the
# License, or (at your option) any later version, with the additions
# listed at the end of the accompanied license file.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
# GNU Affero General Public License for more details.
#
# You should have received a copy of the GNU Affero General Public License
# along with this program.  If not, see <https://www.gnu.org/licenses/>.
#
# NOTE: This program is subject to certain additional terms pursuant to
# Section 7 of the GNU Affero General Public License.  You should have
# received a copy of these additional terms immediately following the
# terms and conditions of the GNU Affero General Public License which
# accompanied this program.
#
# If not, please request a copy through one of the means of contact
# listed here: <https://glutanimate.com/contact/>.
#
# Any modifications to this file must keep this entire header intact.
# Modified 2026-12-05 by vurado22: added a user-configurable colour for the activity
# heatmap and the streak statistics (see custom_color.py and the "Changes in this
# fork" section of README.md). Altered source version of the original Program.
# Based on the Anki add-on Review Heatmap by Glutanimate
# (https://github.com/glutanimate/review-heatmap).

"""
Handles add-on configuration
"""

from typing import Dict

from aqt import mw

from .consts import ADDON
from .custom_color import DEFAULT_CUSTOM_COLOR  # локальное дополнение
from .libaddon.anki.configmanager import ConfigManager

__all__ = ["heatmap_colors", "heatmap_modes", "config_defaults", "config"]

# NOTE: Order is important for a predictable selection dropdown.
# NOTE: Preserving the (key, dict) pair even though the dict only contains one
# key in case we need to provide additional info on each theme in the future.

heatmap_colors: Dict[str, Dict[str, str]] = {
    "lime": {"label": "Lime"},
    "olive": {"label": "Black Red"},
    "ice": {"label": "White"},
    "magenta": {"label": "Magenta"},
    "flame": {"label": "Flame"},
    "white": {"label": "Ice"},
    "red_white": {"label": "Red White"},
    # локальное дополнение: тема из одного пользовательского цвета
    "custom": {"label": "Custom / свой цвет"},
}

heatmap_modes: Dict[str, Dict] = {
    "year": {
        "label": "Yearly Overview",
        "domain": "year",
        "subDomain": "day",
        "range": 1,
        "domLabForm": "%Y",
    },
    "months": {
        "label": "Continuous Timeline",
        "domain": "month",
        "subDomain": "day",
        "range": 9,
        "domLabForm": "%b '%y",
    },
}


config_defaults: Dict[str, Dict] = {
    "synced": {
        "colors": "lime",
        # локальное дополнение: пользовательский цвет и окраска цифр стрика
        "custom_color": DEFAULT_CUSTOM_COLOR,
        "custom_streak": False,
        "mode": "year",
        "limdate": 0,
        "limhist": 0,
        "limfcst": 0,
        "limcdel": False,
        "limresched": True,
        "limdecks": [],
        "version": ADDON.VERSION,
    },
    "profile": {
        "display": {"deckbrowser": True, "overview": True, "stats": True},
        "statsvis": True,
        "hotkeys": {},
        "version": ADDON.VERSION,
    },
}

config: ConfigManager = ConfigManager(
    mw, config_dict=config_defaults, conf_key="heatmap", reset_req=True
)
