class AuthException(Exception):
    """Base exception for all authentication-related errors."""


class UserAlreadyExistsError(AuthException):
    """Raised when a user with the same email already exists."""


class UsernameAlreadyExistsError(AuthException):
    """Raised when a username is already taken."""


class InvalidCredentialsError(AuthException):
    """Raised when email or password is incorrect."""


class InactiveUserError(AuthException):
    """Raised when an inactive user attempts to authenticate."""


class InvalidTokenError(AuthException):
    """Raised when a JWT is invalid or expired."""