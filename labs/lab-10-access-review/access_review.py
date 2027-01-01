"""Lab 10: review the access export of the fictional account. Read data/access_export.json, never a real export.

Rules (apply every one; a finding is a dict {"subject": ..., "code": ..., "detail": ...}):
  ADMIN_NO_2FA            role ADMIN and two_factor is False            (subject: the user e-mail)
  NO_2FA                  any other role and two_factor is False
  TWO_FA_UNKNOWN          two_factor is None: unknown is NOT the same as missing, so never report ADMIN_NO_2FA for it
  EXTERNAL_ADMIN          role ADMIN and the e-mail domain is not in allowed_domains
  EXTERNAL_USER           any other role and the domain is not in allowed_domains
  STALE_USER              last_login_days is more than 90
  WRITE_TOKEN_FOR_READ_PURPOSE   a token whose "needs" is "read" but whose "scope" is "write"   (subject: token_id)
  STALE_TOKEN             a token with last_used_days more than 90
  ORPHAN_TOKEN            a token whose owner is not in the user list
A token that needs write and has write is fine. mask_email keeps the first letter and the domain.
Run the check: python -m checks lab-10
"""


def mask_email(address):
    # TODO: "marketing@lumentea.example" -> "m********@lumentea.example"; a one-letter name stays as it is
    return address


def review(export):
    findings = []
    # TODO: loop over export["users"] and export["api_tokens"] and append findings by the rules above
    return findings


def render(findings):
    # TODO: one line per finding: "<code>: <subject>"; users shown with mask_email, tokens by token_id
    return ""
