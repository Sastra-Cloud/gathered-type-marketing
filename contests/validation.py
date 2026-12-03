"""Shared contact validation for the companion forms."""
import re
import unicodedata

SLUG = re.compile(r'^[a-z0-9][a-z0-9-]{0,61}[a-z0-9]$|^[a-z0-9]$')
EMAIL = re.compile(r'^[^\s@]+@[^\s@]+\.[^\s@]+$')

class Invalid(Exception):
    def __init__(self, message, status=400, code=None, retry_after=None):
        self.status, self.code = status, code
        self.retry_after = retry_after
        super().__init__(message)

def phone(value):
    value = str(value).translate(str.maketrans('០១២៣៤៥៦៧៨៩', '0123456789')).strip()
    if not re.fullmatch(r'\+?[0-9 ()\-.]+', value):
        raise Invalid('Enter a complete phone number, including its country code outside Cambodia.', code='phone')
    digits = re.sub(r'\D', '', value)
    if not value.startswith('+') and re.fullmatch(r'0[1-9][0-9]{7,8}', digits):
        digits = '855' + digits[1:]
    elif not value.startswith('+') and not digits.startswith('855'):
        raise Invalid('Use a Cambodian number starting with 0, or an international number starting with +.', code='phone')
    if not re.fullmatch(r'[1-9][0-9]{7,14}', digits):
        raise Invalid('Enter a complete phone number.', code='phone')
    return '+' + digits

def text(value, maximum, required=False):
    if not isinstance(value, str) or len(value.strip()) > maximum or (required and not value.strip()):
        raise Invalid('Check the form fields and try again.')
    return value.strip()


# Campaign forms support dot-atom mailboxes with DNS hostnames. Legacy forms
# retain their own validation rules.
MAIL_ATOM = r"[a-zA-Z0-9!#$%&'*+/=?^_`{|}~-]+"
MAIL_LOCAL = re.compile(rf'{MAIL_ATOM}(?:\.{MAIL_ATOM})*')
MAIL_LABEL = re.compile(r'[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?')


def campaign_text(value, maximum, required=False, *, multiline=False):
    result = text(value, maximum, required)
    allowed = '\r\n\t' if multiline else ''
    if any(char not in allowed and unicodedata.category(char) in ('Cc', 'Cs') for char in value):
        raise Invalid('Check the form fields and try again.')
    return result


def campaign_email(value, required=False):
    email = campaign_text(value, 191, required)
    if email:
        local, _, domain = email.partition('@')
        labels = domain.split('.')
        if (len(local) > 64 or not MAIL_LOCAL.fullmatch(local) or len(labels) < 2
                or not all(MAIL_LABEL.fullmatch(label) for label in labels)):
            raise Invalid('Enter a valid email address.', code='email')
    return email.lower()
