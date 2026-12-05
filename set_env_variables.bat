@echo off
REM Local development settings. Do not commit real secrets.
SET FLASK_DEBUG=1
SET SECRET_KEY=dev-secret-key
SET APP_PASSWORD=dev-password
echo Environment set for local development.
