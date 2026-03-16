from flask import Flask, render_template, request, redirect, url_for, jsonify
import json
import os
from datetime import datetime

app = Flask(__name__)

# 默认数据文件路径
BOOKMARKS_FILE = 'bookmarks.json'


def set_bookmarks_file(path):
    """设置数据文件路径，用于测试"""
    global BOOKMARKS_FILE
    BOOKMARKS_FILE = path


def load_bookmarks():
    if not os.path.exists(BOOKMARKS_FILE):
        return []
    with open(BOOKMARKS_FILE, 'r', encoding='utf-8') as f:
        bookmarks = json.load(f)
    # 给旧书签添加 visit_count 字段
    for bm in bookmarks:
        if 'visit_count' not in bm:
            bm['visit_count'] = 0
    return bookmarks


def save_bookmarks(bookmarks):
    with open(BOOKMARKS_FILE, 'w', encoding='utf-8') as f:
        json.dump(bookmarks, f, ensure_ascii=False, indent=2)


@app.route('/')
def index():
    bookmarks = load_bookmarks()
    search_query = request.args.get('q', '').strip()

    if search_query:
        filtered = []
        query = search_query.lower()
        for bm in bookmarks:
            if query in bm['title'].lower() or any(query in tag.lower() for tag in bm['tags']):
                filtered.append(bm)
        bookmarks = filtered

    return render_template('index.html', bookmarks=bookmarks, search_query=search_query)


@app.route('/add', methods=['POST'])
def add_bookmark():
    title = request.form.get('title', '').strip()
    url = request.form.get('url', '').strip()
    tags_str = request.form.get('tags', '').strip()

    if not title or not url:
        return redirect(url_for('index'))

    # 确保 URL 有协议前缀
    if not url.startswith(('http://', 'https://')):
        url = 'https://' + url

    tags = [tag.strip() for tag in tags_str.split(',') if tag.strip()]

    bookmarks = load_bookmarks()
    new_bookmark = {
        'id': len(bookmarks) + 1,
        'title': title,
        'url': url,
        'tags': tags,
        'created_at': datetime.now().strftime('%Y-%m-%d %H:%M:%S'),
        'visit_count': 0
    }
    bookmarks.append(new_bookmark)
    save_bookmarks(bookmarks)

    return redirect(url_for('index'))


@app.route('/delete/<int:bookmark_id>', methods=['POST'])
def delete_bookmark(bookmark_id):
    bookmarks = load_bookmarks()
    bookmarks = [bm for bm in bookmarks if bm['id'] != bookmark_id]
    save_bookmarks(bookmarks)
    return redirect(url_for('index'))


@app.route('/visit/<int:bookmark_id>')
def visit_bookmark(bookmark_id):
    bookmarks = load_bookmarks()
    for bm in bookmarks:
        if bm['id'] == bookmark_id:
            bm['visit_count'] = bm.get('visit_count', 0) + 1
            save_bookmarks(bookmarks)
            url = bm['url']
            # 确保 URL 有协议前缀
            if not url.startswith(('http://', 'https://')):
                url = 'https://' + url
            return redirect(url)
    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True, port=5000)
