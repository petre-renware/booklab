"""
Module for description of book meta-data / info as fields (name, type, valudation rules) to be used in HTML forms.

Author: Petre Iordanescu (petre.iordanescu@gmail.com)
"""

import os
import w3lib.url
from datetime import datetime
from pathlib import Path

from flask_wtf import FlaskForm
from wtforms import validators
from wtforms import StringField, DateTimeField, TextAreaField, BooleanField, SubmitField


class BookStructureItem(FlaskForm):
    code = StringField(
        "Cod (directorul destinatie si numele scurt al sectiunii)",
        [validators.length(min = 4, max = 30),
         validators.InputRequired()
        ]
    )
    nav_name = StringField(
        "Denumire intrare meniu navigare",
        [validators.length(min = 4, max = 30),
         validators.InputRequired()
        ]
    )
    summary = StringField(
        "Sumar despre carte",
        [validators.length(min = 0, max = 100)]
    )
    save_stay = SubmitField("Adaugare si RAMINERE")
    save_exit = SubmitField("Adaugare si IESIRE")



