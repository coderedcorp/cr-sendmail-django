from unittest import TestCase
from unittest.mock import patch

from django.core.mail import send_mail
from django.test import override_settings

from cr_sendmail.backends import SendmailError


class SendmailBackendTests(TestCase):
    def test_send_mail_succeeds(self):
        with patch("cr_sendmail.backends.Popen") as popen:
            popen.return_value.communicate.return_value = (
                b"",
                b"sendmail success",
            )
            popen.return_value.returncode = 0
            with override_settings(
                EMAIL_BACKEND="cr_sendmail.backends.SendmailBackend",
                SENDMAIL_BINARY="echo",
            ):
                sent = send_mail(
                    "Test subject",
                    "Test body",
                    "sender@example.com",
                    ["recipient@example.com"],
                )
                self.assertEqual(sent, 1)

    def test_send_mail_fail(self):
        with patch("cr_sendmail.backends.Popen") as popen:
            popen.return_value.communicate.return_value = (
                b"",
                b"sendmail failed",
            )
            popen.return_value.returncode = 1
            with (
                override_settings(
                    EMAIL_BACKEND="cr_sendmail.backends.SendmailBackend",
                    SENDMAIL_BINARY="echo",
                ),
                self.assertRaises(SendmailError),
            ):
                send_mail(
                    "Test subject",
                    "Test body",
                    "sender@example.com",
                    ["recipient@example.com"],
                )

    def test_send_mail_bad_binary(self):
        with (
            override_settings(
                EMAIL_BACKEND="cr_sendmail.backends.SendmailBackend",
                SENDMAIL_BINARY="does_not_exist",
            ),
            self.assertRaises(Exception),  # noqa: B017
        ):
            send_mail(
                "Test subject",
                "Test body",
                "sender@example.com",
                ["recipient@example.com"],
            )
