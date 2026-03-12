from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth import get_user_model
from django.contrib.auth.hashers import check_password

from .models import User
from .forms import UserRegisterForm

# Create your tests here.


class UserLoginFormTest(TestCase):
    def setUp(self):
        user = User.objects.create_user(
            username='test_username',
            email='testemail@example.com',
            password='12345',
            full_name='Full Name Test',
            bio='TestBioTestBioTestBioTestBioTestBioTestBio'
        )

    def tearDown(self):
        pass

    def test_successful_login(self):
        """Test valid data login"""
        self.client.login(username='test_username', password='12345')
        response = self.client.get(reverse('profile'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Hello, test_username')
        self.assertContains(response, 'testemail@example.com')

    def test_invalid_login(self):
        """Test invalid data login"""
        response = self.client.post(reverse('login'), data={
                                    'username': 'invalid_login', 'password': 'invalid_password'})
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].errors)
        self.assertContains(
            response, 'Please enter a correct username and password. Note that both fields may be case-sensitive.')


class UserRegistrationFormTest(TestCase):
    def setUp(self):
        self.client = Client()
        self.register_url = reverse('register')
        self.User = get_user_model()
        self.valid_data = {
            'username': 'test_username_for_register_123',
            'email': 'register_for_test@gmail.com',
            'full_name': 'Full Name Text for Register',
            'password1': '1Ji9123123123KKJ,,4gt%yhn213',
            'password2': '1Ji9123123123KKJ,,4gt%yhn213',
        }
        self.invalid_data = {
            'username': 'test_username_for_register_invalid',
            'email': 'invalid-email',
            'full_name': 'Full Name Text for Register',
            'password1': 'jqwjejqj3e12321321',
            'password2': 'jqwjejqj3e12321321',
        }

    def test_successful_registration(self):
        """Test that a valid POST request creates a new user and redirects correctly."""
        response = self.client.post(
            self.register_url, self.valid_data, follow=True)
        self.assertTrue(self.User.objects.get(
            username='test_username_for_register_123'))
        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, 'user/login.html')

    def test_invalid_registration(self):
        """Test invalid data for registation"""
        response = self.client.post(self.register_url, self.invalid_data)
        self.assertFalse(self.User.objects.filter(username='').exists())
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.context['form'].errors)

    def test_password_mismatch(self):
        """Test that mismatched passwords prevent user creation."""
        mismatched_data = self.valid_data.copy()
        mismatched_data['password2'] = 'invalid_data_pass_12i3hj12hdhbewhdh'
        response = self.client.post(self.register_url, mismatched_data)
        self.assertEqual(response.status_code, 200)
        self.assertFalse(self.User.objects.filter(
            username='test_username_for_register_invalid').exists())
        self.assertIn('password2', response.context['form'].errors)
        self.assertContains(response, 'The two password fields didn’t match.')


class UserLogutTest(TestCase):
    def setUp(self):
        self.client = Client()
        user = User.objects.create_user(
            username='test_username',
            email='testemail@example.com',
            password='12345',
            full_name='Full Name Test',
            bio='TestBioTestBioTestBioTestBioTestBioTestBio'
        )

    def test_successful_logout(self):
        """Test seccessful logout"""
        response = self.client.login(
            username='test_username', password='12345')
        response_logout = self.client.get(reverse('logout'), follow=True)
        self.assertEqual(response_logout.status_code, 200)
        self.assertRedirects(response_logout, reverse('login'))
        self.assertTemplateUsed(response_logout, 'user/login.html')


class UserAccessTest(TestCase):
    def setUp(self):
        self.client = Client()

    def test_gaining_access(self):
        """Test send a get request to a profile and be unauthorized"""
        response = self.client.get(reverse('profile'))
        self.assertRedirects(
            response, f'{reverse('login')}?next={reverse('profile')}', status_code=302)


class UserChangeInfoTest(TestCase):
    def setUp(self):
        self.client = Client()
        user = User.objects.create_user(
            username='test_username',
            email='testemail@example.com',
            password='12345',
            full_name='Full Name Test',
            bio='TestBioTestBioTestBioTestBioTestBioTestBio'
        )

    def test_change_email_and_username(self):
        """Test change email and username"""
        self.client.login(username='test_username', password='12345')
        response_edit_profile = self.client.post(
            reverse('edit_profile'),
            data = {
                'username': 'new_my_test_username',
                'email': 'test_my_email@gmail.com',
                'full_name': 'Full Name Test',
                }, follow=True
            )
        self.assertEqual(response_edit_profile.status_code, 200)
        self.assertRedirects(response_edit_profile, reverse('profile'), status_code=302)
        self.assertTrue(User.objects.get(username='new_my_test_username'))

    def test_change_email_and_username_with_invalid_date(self):
        """Test change email and username with invalid data"""
        self.client.login(username='test_username', password='12345')
        response_edit_profile = self.client.post(
            reverse('edit_profile'),
            data = {
                'username': 'new_my_test_username',
                'email': 'invalid-email',       
            }, follow=True
        )
        self.assertEqual(response_edit_profile.status_code, 200)
        self.assertTrue(response_edit_profile.context['form'].errors)


class UserChangePasswordTest(TestCase):
    def setUp(self):
        self.client = Client()
        user = User.objects.create_user(
            username='test_username',
            email='testemail@example.com',
            password='12345',
            full_name='Full Name Test',
            bio='TestBioTestBioTestBioTestBioTestBioTestBio'
        )

    def test_successful_change_password(self):
        self.client.login(username='test_username', password='12345')
        response_change_password = self.client.post(reverse('change_password'),
                                                    data = {
                                                        'old_password': '12345',
                                                        'new_password1': '0987654321Jjwejqweq0-0__!@',
                                                        'new_password2': '0987654321Jjwejqweq0-0__!@',
                                                        }
                                                    )
        user_new_pass = User.objects.get(username='test_username')
        self.assertTrue(user_new_pass.check_password('0987654321Jjwejqweq0-0__!@'))
        self.assertTrue(response_change_password.status_code, 200)
        self.assertRedirects(response_change_password, reverse('profile'))

    def test_invalid_change_password(self):
        self.client.login(username='test_username', password='12345')
        response_change_password = self.client.post(reverse('change_password'),
                                                    data = {
                                                        'old_password': '12345',
                                                        'new_password1': '-0__!@123123132312123ddd',
                                                        'new_password2': '0987654321Jjwejqweq0-0__!@',
                                                        }
                                                    )
        self.assertTrue(response_change_password.context['form'].errors)