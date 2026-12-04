class AgilusError(Exception):
    status_code = 500
    message = "Internal Server Error"

    def __init__(self, message: str | None = None):
        self.message = message
        super().__init__(self.message)

class BadRequestError(AgilusError):
    status_code = 400
    message = "Bad request"

class UnauthorizedError(AgilusError):
    status_code = 401
    message = "Unauthorized"

class ForbiddenError(AgilusError):
    status_code = 403
    message = "Forbidden"

class NotFoundError(AgilusError):
    status_code = 404
    message = "Not found"

