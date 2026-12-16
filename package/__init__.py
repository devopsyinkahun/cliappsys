from flask import Flask
from flask_migrate import Migrate
from package.config import DevelopmentConfig
from flask_wtf import CSRFProtect

def create_app():
    from package.models import db
    from package.user import user


    demo=Flask(__name__)

    demo.config.from_object(DevelopmentConfig)
    
    db.init_app(demo)
    migrate = Migrate(demo,db)
    csrf=CSRFProtect(demo)

    demo.register_blueprint(user, url_prefix='/users')

    return demo

demo = create_app()







# from package import pages_routes, admin_routes