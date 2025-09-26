# Vue+Flask应用在云服务器的部署

## 项目说明
前端用vue框架搭建，后端用python的flask框架，部署于云服务器上，用Apache2代理
实现以下功能
1. 首页类似Google的搜素引擎
2. 首页添加导航栏，包括"首页"、"新闻"、"关于"
3. 通过搜索显示相关词条，相关词条通过后端调出

## 部署
后端应用backend和前端由vue导出的dist静态文件
backend位置```/var/www/Flaskapp```
dist位置```/var/www/html```
在```/var/www/Flaskapp```目录下创建```wsgi.py```文件，内容如下
```{.python}
import sys
sys.path.insert(0, '/var/www/FlaskApp/backend')
print(sys.path)
from app import app as application
```
在```/etc/apache2/sites-available/```目录下创建```FlaskApp.conf```，内容如下
```
<VirtualHost *:80>
    # 匹配所有未明确指定 ServerName 的 HTTP 请求
    ServerName orpeanut.cn
    ServerAlias www.orpeanut.cn

    Redirect permanent / https://orpeanut.cn/
</VirtualHost>
<VirtualHost *:443>
    ServerName orpeanut.cn
    ServerAlias www.orpeanut.cn

    # SSL 配置
    SSLEngine on
    SSLCertificateFile "/ssl/fullchain.pem"
    SSLCertificateKeyFile "/ssl/certkey.pem"

    # Vue 前端配置
    DocumentRoot /var/www/html/dist

    <Directory /var/www/html/dist>
        Options Indexes FollowSymLinks
        AllowOverride All
        Require all granted
    </Directory>

    # URL 重写规则（用于 Vue Router history 模式）
    <IfModule mod_rewrite.c>
        RewriteEngine On

        # 排除 /api 路径，防止被 Vue 的 SPA fallback 拦截
        RewriteCond %{REQUEST_URI} ^/api/
        RewriteRule ^ - [L]

        # 排除 assets 目录下的请求
        RewriteCond %{REQUEST_URI} ^/assets/.*
        RewriteRule ^ - [L]

        # 正常访问 index.html
        RewriteRule ^index\.html$ - [L]

        # 所有其他请求重定向到 index.html（SPA 支持）
        RewriteCond %{REQUEST_FILENAME} !-f
        RewriteCond %{REQUEST_FILENAME} !-d
        RewriteRule . /index.html [L]
    </IfModule>

    # Flask 后端配置
    WSGIDaemonProcess flaskapp threads=5 user=www-data group=www-data
    WSGIScriptAlias /api /var/www/FlaskApp/wsgi.py

    <Directory /var/www/FlaskApp/backend>
        <Files wsgi.py>
            Require all granted
        </Files>
    </Directory>

    # HTTP 认证头传递（可选）
    RewriteEngine On
    RewriteCond %{HTTP:Authorization} ^(.*)
    RewriteRule .* - [e=HTTP_AUTHORIZATION:%1]

    # 日志设置
    ErrorLog ${APACHE_LOG_DIR}/error.log
    LogLevel warn
    CustomLog ${APACHE_LOG_DIR}/access.log combined
</VirtualHost>
```
启用此配置，关闭其他默认配置
```{.bash}
a2ensite FlaskApp  ## 通过此命令开启配置
a2dissite 000-defult  ## 通过此命令关闭配置
```

重启Apache服务
```
systemctl restart apache2
```
查看日志
```
tail -f /var/log/apache2/access.log
```

## 版本说明
### v1.0
* 首页、搜索页
* 首页导航栏(首页、新闻、关于)
* 搜索词条3个
* 后端词条关键词匹配

### v1.1
* 网页标签优化
* 新增用户登陆注册功能
* 导航栏新闻页优化

