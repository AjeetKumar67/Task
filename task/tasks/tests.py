import json
from django.test import TestCase, Client
from django.urls import reverse
import sqlite3
import os

class TaskAPITestCase(TestCase):
    def setUp(self):
        self.client = Client()
        # Create test database
        self.db_path = os.path.join(os.path.dirname(__file__), '..', 'test_db.sqlite3')
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT,
                due_date DATE,
                status TEXT DEFAULT 'pending'
            )
        ''')
        conn.commit()
        conn.close()

    def tearDown(self):
        if os.path.exists(self.db_path):
            os.remove(self.db_path)

    def test_create_task(self):
        data = {
            'title': 'Test Task',
            'description': 'Test Description',
            'due_date': '2023-12-31',
            'status': 'pending'
        }
        response = self.client.post(reverse('task_list'), data=json.dumps(data), content_type='application/json')
        self.assertEqual(response.status_code, 201)
        self.assertIn('id', response.json())

    def test_get_tasks(self):
        response = self.client.get(reverse('task_list'))
        self.assertEqual(response.status_code, 200)
        self.assertIsInstance(response.json(), list)

    def test_update_task(self):
        # First create a task
        data = {
            'title': 'Test Task',
            'description': 'Test Description',
            'due_date': '2023-12-31',
            'status': 'pending'
        }
        create_response = self.client.post(reverse('task_list'), data=json.dumps(data), content_type='application/json')
        task_id = create_response.json()['id']
        
        # Update the task
        update_data = {
            'title': 'Updated Task',
            'description': 'Updated Description',
            'due_date': '2024-01-01',
            'status': 'completed'
        }
        response = self.client.put(reverse('task_detail', args=[task_id]), data=json.dumps(update_data), content_type='application/json')
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()['title'], 'Updated Task')

    def test_delete_task(self):
        # First create a task
        data = {
            'title': 'Test Task',
            'description': 'Test Description',
            'due_date': '2023-12-31',
            'status': 'pending'
        }
        create_response = self.client.post(reverse('task_list'), data=json.dumps(data), content_type='application/json')
        task_id = create_response.json()['id']
        
        # Delete the task
        response = self.client.delete(reverse('task_detail', args=[task_id]))
        self.assertEqual(response.status_code, 204)
        
        # Verify deletion
        get_response = self.client.get(reverse('task_detail', args=[task_id]))
        self.assertEqual(get_response.status_code, 404)
