from faker import Faker

fake = Faker()


def generate_user_data():
    return {
        "email": fake.unique.email(),
        "password": fake.password(length=10),
        "name": fake.first_name()
    }


class ErrorMessages:
    USER_ALREADY_EXISTS = "User already exists"
    REQUIRED_FIELDS_MISSING = "Email, password and name are required fields"
    INCORRECT_CREDENTIALS = "email or password are incorrect"
    NO_INGREDIENTS_PROVIDED = "Ingredient ids must be provided"
