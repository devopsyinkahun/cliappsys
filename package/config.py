
class Config():
    APP_NAME = 'Clinic App'
    ADMIN_EMAIL = 'admin@hunter.com'

class DevelopmentConfig(Config):
    SQLALCHEMY_DATABASE_URI = "mysql+mysqlconnector://root@localhost/clinappdb"
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SECRET_KEY = 'moatacademy'
