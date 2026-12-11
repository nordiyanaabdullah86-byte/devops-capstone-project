"""
Package: service
Package for the application models and service routes
"""
import os
import sys
from flask import Flask
from flask_cors import CORS
from flask_talisman import Talisman
from service import config
from service.common import log_handlers

# Create Flask application
app = Flask(__name__)
app.config.from_object(config)

# Configure Talisman security headers and CORS policies
talisman = Talisman(app)
CORS(app)

# Import the routes After the Flask app is created
# pylint: disable=wrong-import-position
from service import routes, models  # noqa: F401, E402
from service.common import error_handlers, log_handlers  # noqa: F401, E402

# Set up logging for production
log_handlers.init_logging(app, "gunicorn.error")

app.logger.info(70 * "*")
app.logger.info("  A C C O U N T   S E R V I C E   R U N N I N G  ".center(70, "*"))
app.logger.info(70 * "*")

try:
    models.db.init_app(app)
    with app.app_context():
        models.db.create_all()
except Exception as error:  # pylint: disable=broad-except
    app.logger.critical("%s: Cannot continue", error)
    # sys.exit(status.HTTP_400_BAD_REQUEST)
    sys.exit(400)

app.logger.info("Service initialized!")
