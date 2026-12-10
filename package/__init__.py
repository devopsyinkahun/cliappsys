from flask import Flask
from flask_migrate import Migrate
from package.config import DevelopmentConfig
from package.models import db


demo=Flask(__name__)

demo.config.from_object(DevelopmentConfig)
db.init_app(demo)
migrate = Migrate(demo,db)








from package import pages_routes, admin_routes