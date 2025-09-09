# accounts/tests.py
from django.urls import reverse
from rest_framework import status
from rest_framework.test import APITestCase
from .models import User


class AccountsTests(APITestCase):

    def setUp(self):
        # Create a user for login tests
        self.user = User.objects.create_user(
            username="testuser",
            email="testuser@example.com",
            password="StrongPass123!"
        )

    def test_register_user(self):
        """Test that a new user can register"""
        url = reverse("register")  # We'll map this in urls.py
        data = {
            "username": "newuser",
            "email": "newuser@example.com",
            "password": "NewStrongPass123!"
        }
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)
        self.assertTrue(User.objects.filter(email="newuser@example.com").exists())

    def test_login_user(self):
        """Test that an existing user can log in"""
        url = reverse("login")  # We'll map this in urls.py
        data = {
            "email": "testuser@example.com",
            "password": "StrongPass123!"
        }
        response = self.client.post(url, data, format="json")
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn("access", response.data)  # JWT access token should be returned
        self.assertIn("refresh", response.data)  # JWT refresh token should be returned

    def test_get_me_requires_auth(self):
        """Test that /me/ endpoint requires authentication"""
        url = reverse("me")  # We'll map this in urls.py
        response = self.client.get(url)
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)

