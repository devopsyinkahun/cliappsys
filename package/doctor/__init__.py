from flask import Blueprint

doctor = Blueprint('doctors', __name__, template_folder='templates', static_folder='static')


from package.doctor import routes