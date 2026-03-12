from django.core.management.base import BaseCommand, CommandError
from user.models import User
from post.models import Post
from faker import Faker


fake = Faker()


class Command(BaseCommand):
    def handle(self, *args, **options):
        try:
            # create new profiles
            for i in range(25):
                user = User.objects.create_user(
                    username=f'username_{fake.word()}_{i}',
                    email=fake.email(),
                    password='12345',
                    full_name=fake.name(),
                    bio=fake.text(max_nb_chars=100)
                )
                for _ in range(3):
                    post = Post.objects.create(
                        user=user,
                        caption=fake.text(),
                        image='image.jpg',
                    )
                    print(f'Post for user has been created!')
                print(f"--- User number {i} has been created ---")
                user.save()
        except Exception as e:
            raise e
        
        self.stdout.write(
            self.style.SUCCESS('Data filling into the database')
        )
