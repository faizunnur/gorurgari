from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Category, Product


class HomeViewTest(TestCase):
    def test_home_returns_200(self):
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

    def test_home_contains_brand(self):
        response = self.client.get(reverse('home'))
        self.assertContains(response, 'GorurGari')


class ProductViewTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Electronics', slug='electronics')
        self.product = Product.objects.create(
            category=self.category,
            name='Test Phone',
            slug='test-phone',
            price='299.99',
            stock=10,
            is_active=True,
        )

    def test_product_list_returns_200(self):
        response = self.client.get(reverse('product_list'))
        self.assertEqual(response.status_code, 200)

    def test_product_detail_returns_200(self):
        response = self.client.get(reverse('product_detail', args=[self.product.slug]))
        self.assertEqual(response.status_code, 200)

    def test_product_detail_shows_name(self):
        response = self.client.get(reverse('product_detail', args=[self.product.slug]))
        self.assertContains(response, 'Test Phone')


class CartTest(TestCase):
    def setUp(self):
        self.category = Category.objects.create(name='Clothing', slug='clothing')
        self.product = Product.objects.create(
            category=self.category,
            name='T-Shirt',
            slug='t-shirt',
            price='19.99',
            stock=5,
            is_active=True,
        )

    def test_cart_add_redirects(self):
        response = self.client.post(reverse('cart_add', args=[self.product.pk]))
        self.assertIn(response.status_code, [301, 302])

    def test_cart_detail_returns_200(self):
        response = self.client.get(reverse('cart_detail'))
        self.assertEqual(response.status_code, 200)


class AuthTest(TestCase):
    def test_register_page_returns_200(self):
        response = self.client.get(reverse('register'))
        self.assertEqual(response.status_code, 200)

    def test_login_page_returns_200(self):
        response = self.client.get(reverse('login'))
        self.assertEqual(response.status_code, 200)

    def test_register_creates_user(self):
        response = self.client.post(reverse('register'), {
            'username': 'testuser',
            'password1': 'Str0ngPass!99',
            'password2': 'Str0ngPass!99',
        })
        self.assertEqual(User.objects.filter(username='testuser').count(), 1)
