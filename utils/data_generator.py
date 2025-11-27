from faker import Faker

class DataGenerator:
    @staticmethod
    def get_random_full_name():
        faker = Faker()
        return faker.name()

    @staticmethod
    def get_random_email():
        faker = Faker()
        return faker.email()

    @staticmethod
    def get_random_current_address():
        faker = Faker()
        return faker.address().replace('\n', ', ')
