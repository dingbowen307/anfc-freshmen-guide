# 🚀 部署教程 — 安徽财经大学2026新生官网

## 方式一：本地直接打开（最快）
1. 找到 `anfc-freshmen-guide` 文件夹
2. 双击 `index.html` 即可在浏览器中打开
3. ⚠️ 部分浏览器可能限制本地文件加载CDN资源，推荐用方式二

## 方式二：VS Code Live Server（推荐）
1. 用 VS Code 打开 `anfc-freshmen-guide` 文件夹
2. 安装插件：**Live Server**（搜索 `ritwickdey.liveserver`）
3. 右键 `index.html` → **Open with Live Server**
4. 浏览器自动打开 `http://127.0.0.1:5500`，手机也可访问（同WiFi下）

## 方式三：GitHub Pages（免费上线）
1. 在 GitHub 创建新仓库，上传整个项目文件夹
2. 仓库 → Settings → Pages
3. Source 选择 `main` 分支，文件夹选 `/ (root)`
4. 点击 Save，稍等1-2分钟
5. 访问 `https://你的用户名.github.io/仓库名/`

## 方式四：Netlify（免费+自定义域名）
1. 打开 https://app.netlify.com
2. 注册后点击 **Add new site → Deploy manually**
3. 直接拖拽 `anfc-freshmen-guide` 整个文件夹到页面上
4. 自动部署，生成 `xxx.netlify.app` 地址
5. 可在设置中绑定自己的域名

## 方式五：学校服务器/云主机
```bash
# 把整个文件夹上传到网站根目录（如 /var/www/html/）
scp -r anfc-freshmen-guide/* root@服务器IP:/var/www/html/
# 配置 Nginx 指向 index.html，访问域名即可
```

## 部署前检查清单
- [x] `index.html` 存在且可正常打开
- [x] `css/style.css` 路径正确
- [x] `js/main.js` 引用正确
- [x] 所有 `pages/*.html` 链接可跳转
- [x] Bootstrap/Swiper/FontAwesome CDN 加载正常
- [x] 图片路径 `assets/` 和 `css/*.jpg` 完整
- [x] 留言功能使用 LocalStorage，无需后端

## 添加真实素材
部署前建议替换占位图片：
1. 将实拍照片放入 `assets/douyin/{分类}/` 对应目录
2. 修改各页面中的 `<img src="...">` 指向真实图片路径
3. 将抖音视频的 iframe embed 链接替换 `about:blank`
4. 更新 `js/main.js` 中 Swiper 的图片路径

## 项目文件统计
- 1 个首页
- 5 个学校资讯子页面
- 8 个新生攻略子页面
- 1 个主样式文件
- 1 个主脚本文件
- 1 个抖音采集脚本（Python）
- 完全静态，无需数据库
