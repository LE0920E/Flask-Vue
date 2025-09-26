from flask import Blueprint,render_template,Flask,jsonify,request
import json
bp = Blueprint('main', __name__)
from rapidfuzz import fuzz, process
import os
import sqlite3


BASE_DIR = os.path.dirname(os.path.dirname(__file__))  # 获取当前脚本所在目录
search_json_path = os.path.join(BASE_DIR, 'data', 'search.json')
users_db_path = os.path.join(BASE_DIR, 'data', 'users.db')


@bp.route('/search/<keyword>')
def search(keyword):
    with open(search_json_path, 'r', encoding='utf-8') as f:
        db = json.load(f)

    keyword = keyword.lower()
    matched_results = []

    for category in db:
        items = db[category]

        # 对每个 item 做模糊匹配（title、desc）
        for item in items:
            title = item.get("title", "").lower()
            desc = item.get("desc", "").lower()

            # 计算标题和描述的相似度得分
            title_score = fuzz.partial_ratio(keyword, title)
            desc_score = fuzz.partial_ratio(keyword, desc)

            # 如果标题或描述匹配度超过阈值（例如 60），就认为匹配成功
            if title_score > 60 or desc_score > 60:
                matched_results.append(item)

    return jsonify(matched_results)

# ===== 工具函数：读取用户数据 =====
def get_db_connection():
    conn = sqlite3.connect(users_db_path)
    conn.row_factory = sqlite3.Row  # 允许通过列名访问（如 row['username']）
    return conn



@bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "用户名和密码不能为空"}), 400

    conn = get_db_connection()
    try:
        user = conn.execute('SELECT * FROM users WHERE username = ?', (username,)).fetchone()
        if user:
            return jsonify({"error": "用户名已存在"}), 400

        # 插入新用户
        conn.execute(
            'INSERT INTO users (username, password, is_admin) VALUES (?, ?, ?)',
            (username, password, False)
        )
        conn.commit()
        return jsonify({"message": "注册成功"}), 201
    except Exception as e:
        return jsonify({"error": "注册失败", "details": str(e)}), 500
    finally:
        conn.close()


@bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')

    if not username or not password:
        return jsonify({"error": "用户名和密码不能为空"}), 400

    conn = get_db_connection()
    try:
        user = conn.execute(
            'SELECT username, is_admin FROM users WHERE username = ? AND password = ?',
            (username, password)
        ).fetchone()

        if user:
            return jsonify({
                "username": user['username'],
                "is_admin": bool(user['is_admin']),
                "message": "登录成功"
            }), 200
        else:
            return jsonify({"error": "用户名或密码错误"}), 401
    except Exception as e:
        return jsonify({"error": "登录失败", "details": str(e)}), 500
    finally:
        conn.close()