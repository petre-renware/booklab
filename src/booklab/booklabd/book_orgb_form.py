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
#TODO update form to ORGB functionality
    code = StringField(
        "Cod (directorul destinatie - daca exista va fi suprascris)",
        [validators.length(min = 4, max = 20),
         validators.InputRequired()
        ]
    )
    short_desc = StringField(
        "Titlu",
        [validators.length(min = 4, max = 20),
         validators.InputRequired()
        ]
    )
    description = StringField(
        "Descriere",
        [validators.length(min = 0, max = 250)]
    )
    copyright = StringField(
        "Copyright",
        [validators.length(min = 0, max = 20)]
    )
    site_author = StringField(
        "Autor",
        [validators.length(min = 0, max = 20)]
    )
    notes = StringField(
        "Note",
        [validators.length(min = 0, max = 250)]
    )
    closed = BooleanField(
        "Inchisa (non editabila)"
    )
    # NOTE: all other book_catalog fields are calculated by system

