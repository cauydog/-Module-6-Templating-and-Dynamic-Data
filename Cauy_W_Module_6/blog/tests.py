from datetime import timedelta
from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone
from .models import Post

class BlogTemplateTests(TestCase):
    def setUp(self):
        self.user = get_user_model().objects.create_user(username='example', password='local-test-only')

    def test_published_post_appears_but_draft_does_not(self):
        Post.objects.create(author=self.user, title='Visible post', text='Published text', published_date=timezone.now() - timedelta(days=1))
        Post.objects.create(author=self.user, title='Draft post', text='Draft text', published_date=None)
        response = self.client.get(reverse('post_list'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Visible post')
        self.assertNotContains(response, 'Draft post')
        self.assertTemplateUsed(response, 'blog/base.html')
        self.assertTemplateUsed(response, 'blog/post_list.html')

    def test_empty_message_when_no_published_posts(self):
        response = self.client.get(reverse('post_list'))
        self.assertContains(response, 'No published posts yet')
