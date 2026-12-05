#!/usr/bin/env python3
# SPDX-License-Identifier: MIT
"""Regenerate index.html from course_content.py. Run from anywhere:  python3 build_html.py"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["COURSE_ROOT"] = HERE
sys.path.insert(0, HERE)

import coursekit            # noqa: E402
import course_content       # noqa: E402  (registers weeks via coursekit.week)

coursekit.build(course_content)
