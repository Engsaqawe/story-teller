from flask_wtf import FlaskForm
from flask_wtf.file import FileField, FileAllowed
from wtforms import StringField, TextAreaField, SelectField, PasswordField
from wtforms.validators import DataRequired, Length, Optional
from wtforms.widgets import TextArea

class LoginForm(FlaskForm):
    username = StringField('Username', validators=[DataRequired()])
    password = PasswordField('Password', validators=[DataRequired()])

class StoryForm(FlaskForm):
    title_som = StringField('Title (Somali)', validators=[DataRequired(), Length(max=200)])
    title_eng = StringField('Title (English)', validators=[DataRequired(), Length(max=200)])
    excerpt_som = TextAreaField('Excerpt (Somali)', validators=[Optional()])
    excerpt_eng = TextAreaField('Excerpt (English)', validators=[Optional()])
    content_som = TextAreaField('Content (Somali)', validators=[DataRequired()], widget=TextArea())
    content_eng = TextAreaField('Content (English)', validators=[DataRequired()], widget=TextArea())
    image = FileField('Cover Image', validators=[Optional(), FileAllowed(['jpg', 'jpeg', 'png', 'webp'], 'Images only!')])
    status = SelectField('Status', choices=[('draft', 'Draft'), ('published', 'Published')], validators=[DataRequired()])
    category_id = SelectField('Category', coerce=int, validators=[DataRequired()])