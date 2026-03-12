import io  # <--- Потрібно для роботи з байтами
from PIL import Image
from django.core.files.uploadedfile import SimpleUploadedFile # <--- Потрібно для Django
from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from .models import Post # Не забудь імпортувати модель Post

User = get_user_model()

class PostCreateTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='test_username',
            email='testemail@example.com',
            password='12345',
            full_name='Full Name Test',
            bio='TestBio'
        )

    def test_successful_add_post(self):
        self.client.login(username='test_username', password='12345')
        img = Image.new('RGB', (150, 150), color='red')
        buffer = io.BytesIO()
        img.save(buffer, format='JPEG')
        buffer.seek(0) 
        img_file = SimpleUploadedFile(
            name='test_image.jpg', 
            content=buffer.getvalue(), 
            content_type='image/jpeg'
        )
        response_add_photo = self.client.post(
            reverse('post_create'), 
            data={'image': img_file, 'caption': 'test caption'}
        )
        self.assertRedirects(response_add_photo, reverse('profile'))
        self.assertEqual(Post.objects.count(), 1)
        self.assertEqual(Post.objects.first().caption, 'test caption')

    def test_invalid_add_post(self):
        """Test invalid add post"""
        self.client.login(username='test_username', password='12345')
        response = self.client.post(reverse('post_create'), data={'caption': 'no image'})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(Post.objects.count(), 0)
        self.assertTrue(response.context['form'].errors)


class FeedViewTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.user = User.objects.create_user(
            username='feed_tester',
            email='test@example.com',
            password='12345'
        )
        self.post1 = Post.objects.create(
            user=self.user,
            caption='Old Post',
            image='posts_images/test1.jpg'
        )
        self.post2 = Post.objects.create(
            user=self.user,
            caption='New Post',
            image='posts_images/test2.jpg'
        )

    def test_feed_list(self):
        response = self.client.get(reverse('feed_view'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Old Post')
        self.assertContains(response, 'New Post')
        self.assertContains(response, 'feed_tester')

    def test_feed_order(self):
        response = self.client.get(reverse('feed_view'))
        posts_in_context = response.context['posts']
        self.assertEqual(posts_in_context[0], self.post2)