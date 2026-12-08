from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent

SECRET_KEY = "test-only"
INSTALLED_APPS = ["testproject"]
DEFAULT_AUTO_FIELD = "django.db.models.AutoField"

EMAIL_BACKEND = "cr_sendmail.backends.SendmailBackend"
SENDMAIL_BINARY = "echo"
