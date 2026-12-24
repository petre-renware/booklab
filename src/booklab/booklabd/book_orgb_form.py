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
        "Cod (directorul destinatie)",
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
    title = StringField(
        "Titlu in carte",
        [validators.length(min = 0, max = 100)]
    )
    exit_after_save = BooleanField(
        "Iesire dupa adaugare",
        default = False
    )
    salvare = SubmitField("Adaugare")




