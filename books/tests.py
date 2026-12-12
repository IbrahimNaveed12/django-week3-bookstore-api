import secrets
from decimal import Decimal
from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APITestCase, APIClient

from .models import Book


class BookWebsiteTests(TestCase):
    def setUp(self):
        self.test_password = secrets.token_urlsafe(32)
        self.user = User.objects.create_user(username='alice', password=self.test_password)
        self.book = Book.objects.create(
            title='Clean Code',
            author='Robert C. Martin',
            price=Decimal('39.99'),
            stock=10,
        )

    def test_public_list_and_detail(self):
        list_res = self.client.get(reverse('book_list'))
        detail_res = self.client.get(reverse('book_detail', args=[self.book.pk]))
        self.assertEqual(list_res.status_code, 200)
        self.assertEqual(detail_res.status_code, 200)
        self.assertContains(list_res, 'Clean Code')

    def test_anonymous_create_redirects_to_login(self):
        res = self.client.get(reverse('book_create'))
        self.assertRedirects(res, '/accounts/login/?next=/books/new/')

    def test_logged_in_create_edit_delete(self):
        self.client.login(username='alice', password=self.test_password)

        create_res = self.client.post(reverse('book_create'), {
            'title': 'Fluent Python',
            'author': 'Luciano Ramalho',
            'price': '49.50',
            'stock': 3,
        })
        self.assertEqual(create_res.status_code, 302)
        new_book = Book.objects.get(title='Fluent Python')

        edit_res = self.client.post(reverse('book_update', args=[new_book.pk]), {
            'title': 'Fluent Python 2nd Ed',
            'author': 'Luciano Ramalho',
            'price': '52.00',
            'stock': 4,
        })
        self.assertEqual(edit_res.status_code, 302)
        new_book.refresh_from_db()
        self.assertEqual(new_book.title, 'Fluent Python 2nd Ed')

        del_res = self.client.post(reverse('book_delete', args=[new_book.pk]))
        self.assertEqual(del_res.status_code, 302)
        self.assertFalse(Book.objects.filter(pk=new_book.pk).exists())

    def test_short_title_validation_error(self):
        self.client.login(username='alice', password=self.test_password)
        res = self.client.post(reverse('book_create'), {
            'title': 'Hi',
            'author': 'Test Author',
            'price': '10.00',
            'stock': 1,
        })
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Title must be at least 3 characters long.')

    def test_search_filter(self):
        Book.objects.create(title='Python Crash Course', author='Eric Matthes', price=Decimal('29.99'), stock=5)
        res = self.client.get(reverse('book_list'), {'q': 'Python'})
        self.assertEqual(res.status_code, 200)
        self.assertContains(res, 'Python Crash Course')
        self.assertNotContains(res, 'Clean Code')

    def test_dashboard_requires_login(self):
        anon_res = self.client.get(reverse('dashboard'))
        self.assertRedirects(anon_res, '/accounts/login/?next=/dashboard/')

        self.client.login(username='alice', password=self.test_password)
        auth_res = self.client.get(reverse('dashboard'))
        self.assertEqual(auth_res.status_code, 200)
        self.assertContains(auth_res, 'Total Books')

    def test_signup_and_logout_methods(self):
        signup_password = secrets.token_urlsafe(32)
        signup_res = self.client.post(reverse('signup'), {
            'username': 'bob',
            'password1': signup_password,
            'password2': signup_password,
        })
        self.assertEqual(signup_res.status_code, 302)
        self.assertTrue(User.objects.filter(username='bob').exists())

        self.client.login(username='bob', password=signup_password)
        get_logout = self.client.get(reverse('logout'))
        self.assertEqual(get_logout.status_code, 405)

        post_logout = self.client.post(reverse('logout'))
        self.assertEqual(post_logout.status_code, 302)


class BookAPITests(APITestCase):
    def setUp(self):
        self.test_password = secrets.token_urlsafe(32)
        self.user = User.objects.create_user(username='apiuser', password=self.test_password)
        self.book = Book.objects.create(
            title='Clean Code',
            author='Robert C. Martin',
            price=Decimal('39.99'),
            stock=10,
        )
        self.client = APIClient()

    def get_tokens(self):
        res = self.client.post('/api/token/', {
            'username': 'apiuser',
            'password': self.test_password,
        }, format='json')
        return res

    def test_anonymous_list_and_blocked_post(self):
        get_res = self.client.get('/api/books/')
        self.assertEqual(get_res.status_code, 200)

        post_res = self.client.post('/api/books/', {
            'title': 'New Book',
            'author': 'Someone',
            'price': '15.00',
            'stock': 2,
        }, format='json')
        self.assertEqual(post_res.status_code, 401)

    def test_token_valid_and_invalid(self):
        ok_res = self.get_tokens()
        self.assertEqual(ok_res.status_code, 200)
        self.assertIn('access', ok_res.data)
        self.assertIn('refresh', ok_res.data)

        bad_res = self.client.post('/api/token/', {
            'username': 'apiuser',
            'password': secrets.token_urlsafe(32),
        }, format='json')
        self.assertEqual(bad_res.status_code, 401)

    def test_authenticated_crud_and_errors(self):
        tokens = self.get_tokens().data
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + tokens['access'])

        create_res = self.client.post('/api/books/', {
            'title': 'Fluent Python',
            'author': 'Luciano Ramalho',
            'price': '49.50',
            'stock': 3,
        }, format='json')
        self.assertEqual(create_res.status_code, 201)
        book_id = create_res.data['id']

        get_res = self.client.get(f'/api/books/{book_id}/')
        self.assertEqual(get_res.status_code, 200)

        put_res = self.client.put(f'/api/books/{book_id}/', {
            'title': 'Fluent Python Updated',
            'author': 'Luciano Ramalho',
            'price': '55.00',
            'stock': 5,
        }, format='json')
        self.assertEqual(put_res.status_code, 200)

        patch_res = self.client.patch(f'/api/books/{book_id}/', {'stock': 9}, format='json')
        self.assertEqual(patch_res.status_code, 200)

        bad_price = self.client.post('/api/books/', {
            'title': 'Invalid Price Book',
            'author': 'Author',
            'price': '0.00',
            'stock': 1,
        }, format='json')
        self.assertEqual(bad_price.status_code, 400)

        bad_stock = self.client.post('/api/books/', {
            'title': 'Negative Stock Book',
            'author': 'Author',
            'price': '10.00',
            'stock': -1,
        }, format='json')
        self.assertEqual(bad_stock.status_code, 400)

        del_res = self.client.delete(f'/api/books/{book_id}/')
        self.assertEqual(del_res.status_code, 204)

        missing_res = self.client.get(f'/api/books/{book_id}/')
        self.assertEqual(missing_res.status_code, 404)

    def test_me_and_refresh_and_docs(self):
        anon_me = self.client.get('/api/me/')
        self.assertEqual(anon_me.status_code, 401)

        tokens = self.get_tokens().data
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + tokens['access'])
        auth_me = self.client.get('/api/me/')
        self.assertEqual(auth_me.status_code, 200)
        self.assertEqual(auth_me.data['username'], 'apiuser')

        self.client.credentials()
        refresh_res = self.client.post('/api/token/refresh/', {'refresh': tokens['refresh']}, format='json')
        self.assertEqual(refresh_res.status_code, 200)
        self.assertIn('access', refresh_res.data)

        schema_res = self.client.get('/api/schema/')
        docs_res = self.client.get('/api/docs/')
        self.assertEqual(schema_res.status_code, 200)
        self.assertEqual(docs_res.status_code, 200)
