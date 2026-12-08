#!/usr/bin/env python3

# This WSGI is included for information. The Yoda playbook uses its own WSGI
# file to start the EUS.

import os
import sys

from yoda_eus import app

application = app.create_app(config_filename="/var/www/extuser/flask.cfg")
