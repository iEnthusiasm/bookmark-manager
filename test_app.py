import unittest
import os
import tempfile
import json
from app import app, set_bookmarks_file, load_bookmarks, save_bookmarks


class TestBookmarkApp(unittest.TestCase):

    def setUp(self):
        """每个测试前运行：创建临时数据文件和测试客户端"""
        self.db_fd, self.db_path = tempfile.mkstemp(suffix='.json')
        set_bookmarks_file(self.db_path)
        app.config['TESTING'] = True
        self.client = app.test_client()

        # 初始化空的书签数据
        save_bookmarks([])

    def tearDown(self):
        """每个测试后运行：关闭并删除临时文件"""
        os.close(self.db_fd)
        os.unlink(self.db_path)

    def add_test_bookmark(self, title='测试书签', url='https://example.com', tags=''):
        """辅助方法：添加测试书签"""
        return self.client.post('/add', data={
            'title': title,
            'url': url,
            'tags': tags
        }, follow_redirects=True)

    def test_add_bookmark_success(self):
        """测试：添加书签是否成功"""
        response = self.add_test_bookmark('GitHub', 'https://github.com', '代码, 技术')
        self.assertEqual(response.status_code, 200)

        # 检查数据是否保存
        bookmarks = load_bookmarks()
        self.assertEqual(len(bookmarks), 1)
        self.assertEqual(bookmarks[0]['title'], 'GitHub')
        self.assertEqual(bookmarks[0]['url'], 'https://github.com')
        self.assertEqual(bookmarks[0]['tags'], ['代码', '技术'])
        self.assertEqual(bookmarks[0]['visit_count'], 0)

    def test_add_bookmark_auto_https(self):
        """测试：添加书签时自动添加 https 前缀"""
        self.add_test_bookmark('Google', 'google.com')
        bookmarks = load_bookmarks()
        self.assertEqual(bookmarks[0]['url'], 'https://google.com')

    def test_add_bookmark_missing_fields(self):
        """测试：缺少必填字段时不添加"""
        # 缺少标题
        self.client.post('/add', data={'title': '', 'url': 'https://example.com'})
        # 缺少 URL
        self.client.post('/add', data={'title': 'Test', 'url': ''})

        bookmarks = load_bookmarks()
        self.assertEqual(len(bookmarks), 0)

    def test_delete_bookmark_success(self):
        """测试：删除书签是否成功"""
        # 先添加一个书签
        self.add_test_bookmark('要删除的书签', 'https://delete.me')
        bookmarks = load_bookmarks()
        bookmark_id = bookmarks[0]['id']
        self.assertEqual(len(bookmarks), 1)

        # 删除书签
        response = self.client.post(f'/delete/{bookmark_id}', follow_redirects=True)
        self.assertEqual(response.status_code, 200)

        # 检查是否已删除
        bookmarks = load_bookmarks()
        self.assertEqual(len(bookmarks), 0)

    def test_delete_nonexistent_bookmark(self):
        """测试：删除不存在的书签不会报错"""
        response = self.client.post('/delete/999', follow_redirects=True)
        self.assertEqual(response.status_code, 200)

    def test_search_in_title(self):
        """测试：在标题中搜索"""
        self.add_test_bookmark('Python 教程', 'https://python.org', '编程')
        self.add_test_bookmark('Flask 文档', 'https://flask.pocoo.org', '框架')
        self.add_test_bookmark('Java 入门', 'https://java.com', '编程')

        response = self.client.get('/?q=Python')
        html = response.get_data(as_text=True)
        self.assertIn('Python 教程', html)
        self.assertNotIn('Flask 文档', html)
        self.assertNotIn('Java 入门', html)

    def test_search_in_tags(self):
        """测试：在标签中搜索"""
        self.add_test_bookmark('GitHub', 'https://github.com', '代码, 技术')
        self.add_test_bookmark('豆瓣', 'https://douban.com', '娱乐, 生活')
        self.add_test_bookmark('Stack Overflow', 'https://stackoverflow.com', '技术, 问答')

        response = self.client.get('/?q=技术')
        html = response.get_data(as_text=True)
        self.assertIn('GitHub', html)
        self.assertIn('Stack Overflow', html)
        self.assertNotIn('豆瓣', html)

    def test_search_case_insensitive(self):
        """测试：搜索不区分大小写"""
        self.add_test_bookmark('Python Tutorial', 'https://python.org', 'Programming')

        response = self.client.get('/?q=python')
        html = response.get_data(as_text=True)
        self.assertIn('Python Tutorial', html)

        response = self.client.get('/?q=PROGRAMMING')
        html = response.get_data(as_text=True)
        self.assertIn('Python Tutorial', html)

    def test_search_no_results(self):
        """测试：搜索无结果时显示提示"""
        self.add_test_bookmark('测试', 'https://example.com')

        response = self.client.get('/?q=不存在的关键词')
        html = response.get_data(as_text=True)
        self.assertIn('没有找到匹配的书签', html)

    def test_visit_count_increments(self):
        """测试：访问计数是否正确 +1"""
        self.add_test_bookmark('测试访问', 'https://example.com')
        bookmarks = load_bookmarks()
        bookmark_id = bookmarks[0]['id']
        self.assertEqual(bookmarks[0]['visit_count'], 0)

        # 第一次访问
        self.client.get(f'/visit/{bookmark_id}')
        bookmarks = load_bookmarks()
        self.assertEqual(bookmarks[0]['visit_count'], 1)

        # 第二次访问
        self.client.get(f'/visit/{bookmark_id}')
        bookmarks = load_bookmarks()
        self.assertEqual(bookmarks[0]['visit_count'], 2)

    def test_visit_redirects_to_url(self):
        """测试：访问路由正确重定向"""
        self.add_test_bookmark('重定向测试', 'https://example.com')
        bookmarks = load_bookmarks()
        bookmark_id = bookmarks[0]['id']

        response = self.client.get(f'/visit/{bookmark_id}')
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.location, 'https://example.com')

    def test_visit_nonexistent_bookmark(self):
        """测试：访问不存在的书签重定向到首页"""
        response = self.client.get('/visit/999')
        self.assertEqual(response.status_code, 302)
        self.assertEqual(response.location, '/')


if __name__ == '__main__':
    unittest.main()
