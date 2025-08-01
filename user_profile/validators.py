from django.core.exceptions import ValidationError
from django.utils.deconstruct import deconstructible


@deconstructible
class NameValidator:
    def __init__(self, message=None):
        self.message = message

    @property
    def message(self):
        return self.__message

    @message.setter
    def message(self, value):
        self.__message = value or 'Name must start with a capital letter!'

    def __call__(self, value):
        if not value.capitalize():
            raise ValidationError(self.message)
