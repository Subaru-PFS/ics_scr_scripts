from flask_wtf import FlaskForm
from wtforms import SubmitField
from wtforms.fields.html5 import DateField, TimeField
from wtforms_components import SelectMultipleField
from wtforms.validators import DataRequired, Optional


class GraphForm(FlaskForm):

    from .choices import metric_choices

    start_date = DateField(label='Start Date', validators=[DataRequired()])
    start_time = TimeField(label='Start Time', validators=[DataRequired()])
    end_date = DateField(label='End Date', validators=[DataRequired()])
    end_time = TimeField(label='End Time', validators=[DataRequired()])
    metrics = SelectMultipleField(label='Metrics', choices=metric_choices, validators=[Optional()])
    graph = SubmitField(label='Graph')
    csv = SubmitField(label='CSV')
    json = SubmitField(label='JSON')
