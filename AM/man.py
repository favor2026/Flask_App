from flask import Flask 
from flask_sqlalchemy import SQLAlchemy
from flask_wtf import FlaskForm
from wtforms import StringField,IntegerField,PasswordField
from wtforms.validators import InputRequired,Email,Length
from flask_bcrypt import Bcrypt
app=Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///school.db'
app.config['SECRET_KEY']='$hhhyhg%#$89897'
db=SQLAlchemy(app)
bcrypt=Bcrypt(app)
class Student(db.Model):
    stud_id=db.Column(db.Integer,primary_key=True)
    stud_name=db. Column(db.String(20))
    stud_age=db.Column(db.Integer)
class StudentRegisterForm(FlaskForm):
    student_name=StringField('stud_name',validators=[InputRequired(),Length(min=5,max=10)])
    student_age=IntegerField('stud_age',validators=[InputRequired])

with app.app_context():
    db.create_all()
@app.route('/')
def index():
    return 'Welcome to python'
@app.route('/about')
def aboutme():
    return 'About my life'
if __name__=='__main__':
    app.run(debug=True)
