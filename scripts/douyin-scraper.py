"""
安徽财经大学新生官网 - 抖音素材自动化采集脚本
===================================================
用途：批量采集抖音平台带 #安徽财经大学 #安财新生 #安财校园 标签的图文视频素材
注意：本脚本仅供学习参考，使用前请确保遵守抖音平台使用协议和内容版权相关规定
建议：优先联系原创博主获取授权，所有素材标注来源

依赖安装：pip install requests playwright beautifulsoup4
首次运行：playwright install chromium
"""

import os
import json
import time
import hashlib
import re
from pathlib import Path
from datetime import datetime
from typing import Optional

# ========== 配置区 ==========
BASE_DIR = Path(__file__).parent.parent  # anfc-freshmen-guide 根目录
ASSETS_DIR = BASE_DIR / "assets" / "douyin"

# 采集标签
HASHTAGS = [
    "安徽财经大学",
    "安财新生",
    "安财校园",
    "安财宿舍",
    "安财食堂",
    "安财军训",
    "安财报到",
    "安财图书馆",
    "安财社团",
    "安财美食",
    "安财出行",
    "蚌埠大学城",
]

# 素材分类映射
CATEGORY_MAP = {
    "arrival":    ["报到", "入学", "录取", "接站", "证件", "行李"],
    "dorm":       ["宿舍", "上床下桌", "空调", "卫浴", "水电", "收纳", "改造"],
    "dining":     ["食堂", "美食", "窗口", "早餐", "午餐", "晚餐", "探店", "小吃"],
    "study":      ["图书馆", "自习", "选课", "考证", "四六级", "考研", "打印"],
    "campus":     ["校园", "环境", "风景", "教学楼", "体育场", "快递", "超市"],
    "military":   ["军训", "队列", "汇演", "方阵"],
    "clubs":      ["社团", "学生会", "招新", "活动", "运动会", "晚会"],
    "transport":  ["出行", "公交", "高铁", "火车", "万达", "美食街", "蚌埠"],
    "pitfalls":   ["避坑", "骗局", "踩坑", "兼职", "反诈", "经验"],
}

# 过滤关键词（排除）
FILTER_KEYWORDS = [
    "广告", "引流", "加微信", "私聊", "付费咨询",
    "其他学校", "别的大学", "不是安财",
]

def get_category(text: str) -> str:
    """根据文本内容自动分类"""
    text_lower = text.lower()
    for cat, keywords in CATEGORY_MAP.items():
        for kw in keywords:
            if kw in text_lower:
                return cat
    return "other"

def should_filter(text: str) -> bool:
    """检查是否需要过滤"""
    for kw in FILTER_KEYWORDS:
        if kw in text:
            return True
    return False

def sanitize_filename(filename: str) -> str:
    """清理文件名"""
    filename = re.sub(r'[<>:"/\\|?*]', '_', filename)
    return filename[:100]  # 限制长度

def download_media(url: str, save_path: Path) -> bool:
    """下载媒体文件"""
    # TODO: 实现实际下载逻辑（需处理抖音防盗链）
    # 建议使用 playwright 模拟浏览器行为
    print(f"  📥 下载: {url} -> {save_path}")
    return True

# ========== 核心采集逻辑 ==========

class DouyinScraper:
    """
    抖音素材采集器

    采集流程：
    1. 按标签搜索抖音内容
    2. 过滤广告/虚假/无关内容
    3. 提取图文+视频素材
    4. 分类存储到 assets/douyin/{category}/
    5. 生成素材索引JSON
    """

    def __init__(self):
        self.assets_dir = ASSETS_DIR
        self.metadata = []  # 素材元数据列表

    def setup_dirs(self):
        """创建分类目录"""
        for cat in CATEGORY_MAP.keys():
            (self.assets_dir / cat).mkdir(parents=True, exist_ok=True)
        print(f"✅ 素材目录已创建: {self.assets_dir}")

    def search_by_hashtag(self, hashtag: str, max_count: int = 50) -> list:
        """
        按标签搜索抖音内容

        实际实现方案：
        1. 使用 Playwright 打开抖音搜索页
        2. 模拟滚动加载更多
        3. 提取视频/图文信息
        """
        print(f"🔍 搜索标签: #{hashtag}")
        results = []
        # TODO: 实现Playwright自动化搜索逻辑
        # 参考代码框架：
        # page.goto(f'https://www.douyin.com/search/{hashtag}')
        # 等待内容加载，遍历卡片提取数据
        return results

    def extract_media_info(self, item: dict) -> Optional[dict]:
        """提取单条内容的媒体信息"""
        desc = item.get('desc', '')

        # 过滤
        if should_filter(desc):
            return None

        # 分类
        category = get_category(desc)

        return {
            'id': item.get('aweme_id', ''),
            'desc': desc[:200],
            'author': item.get('author', {}).get('nickname', '未知'),
            'author_id': item.get('author', {}).get('unique_id', ''),
            'category': category,
            'images': item.get('images', []),      # 图文笔记的图片
            'video_url': item.get('video', {}).get('play_addr', {}).get('url_list', []),
            'cover_url': item.get('video', {}).get('cover', {}).get('url_list', []),
            'like_count': item.get('statistics', {}).get('digg_count', 0),
            'create_time': item.get('create_time', 0),
        }

    def save_media(self, info: dict) -> bool:
        """保存媒体文件并记录元数据"""
        cat_dir = self.assets_dir / info['category']
        prefix = sanitize_filename(f"{info['author']}_{info['id'][:8]}")

        # 保存图片
        for i, img_url in enumerate(info.get('images', [])):
            ext = '.jpg'
            filename = f"{prefix}_img{i}{ext}"
            download_media(img_url, cat_dir / filename)

        # 保存视频封面
        for i, cover_url in enumerate(info.get('cover_url', [])):
            filename = f"{prefix}_cover.jpg"
            download_media(cover_url, cat_dir / filename)

        # 记录元数据
        self.metadata.append({
            'filename_prefix': prefix,
            'category': info['category'],
            'author': info['author'],
            'author_id': info['author_id'],
            'desc': info['desc'],
            'source_url': f"https://www.douyin.com/video/{info['id']}",
            'collected_at': datetime.now().isoformat(),
        })
        return True

    def generate_index(self):
        """生成素材索引JSON文件"""
        index_path = self.assets_dir / "media_index.json"
        with open(index_path, 'w', encoding='utf-8') as f:
            json.dump(self.metadata, f, ensure_ascii=False, indent=2)
        print(f"📋 素材索引已生成: {index_path} ({len(self.metadata)} 条)")

    def generate_html_snippets(self):
        """
        生成可直接嵌入HTML的素材引用代码

        输出格式示例：
        <img src="assets/douyin/dorm/安财学姐_abc123_img0.jpg" alt="宿舍实拍">
        <small class="text-muted">来源：抖音@安财学姐</small>
        """
        snippets = []
        for m in self.metadata:
            cat = m['category']
            prefix = m['filename_prefix']
            snippet = f"""
<!-- {m['desc'][:50]}... -->
<div class="media-item">
  <img src="assets/douyin/{cat}/{prefix}_img0.jpg"
       alt="{m['desc'][:50]}" loading="lazy"
       onerror="this.style.background='#e3f2fd'">
  <div class="source-tag">
    📷 来源：抖音@{m['author']} ·
    <a href="{m['source_url']}" target="_blank">查看原视频</a>
  </div>
</div>"""
            snippets.append(snippet)
        return '\n'.join(snippets)

    def run(self, max_per_tag: int = 30):
        """执行完整采集流程"""
        print("=" * 60)
        print("🎬 安徽财经大学抖音素材采集器")
        print(f"📅 采集时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("=" * 60)

        self.setup_dirs()

        total_collected = 0
        for tag in HASHTAGS:
            print(f"\n--- 采集 #{tag} ---")
            items = self.search_by_hashtag(tag, max_per_tag)

            for item in items:
                info = self.extract_media_info(item)
                if info and self.save_media(info):
                    total_collected += 1
                    print(f"  ✅ [{info['category']}] {info['author']}: {info['desc'][:40]}...")

            # 控制频率，避免被限
            time.sleep(2)

        self.generate_index()
        print(f"\n🎉 采集完成！共收集 {total_collected} 条有效素材")

        # 输出HTML引用代码
        snippets = self.generate_html_snippets()
        snippets_path = self.assets_dir / "media_snippets.html"
        snippets_path.write_text(snippets, encoding='utf-8')
        print(f"📝 HTML引用代码已生成: {snippets_path}")

        return total_collected


# ========== 素材存储管理方案 ==========
"""
目录命名规则：
assets/douyin/
├── arrival/         # 报到入学相关素材
│   ├── 博主ID_视频ID_img0.jpg
│   ├── 博主ID_视频ID_cover.jpg
│   └── 博主ID_视频ID.mp4（如有）
├── dorm/            # 宿舍生活素材
├── dining/          # 食堂美食素材
├── study/           # 学习备考素材
├── campus/          # 校园环境素材
├── military/        # 军训相关素材
├── clubs/           # 社团活动素材
├── transport/       # 出行交通素材
├── pitfalls/        # 避坑经验素材
├── other/           # 未分类素材
├── media_index.json # 素材索引（含来源标注）
└── media_snippets.html # 可直接嵌入网页的HTML片段

文件命名规则：
{博主昵称}_{视频ID前8位}_{类型}{序号}.{扩展名}
示例：安财学姐_abc12345_img0.jpg

来源标注规范（每个素材页面必备）：
<small class="text-muted">📌 来源：抖音@博主昵称 · 原视频链接</small>
"""

# ========== 使用说明 ==========
"""
## 环境准备
```bash
pip install playwright beautifulsoup4
playwright install chromium
```

## 手动替代方案（推荐）
由于抖音反爬机制较强，建议采用以下方式：
1. 在抖音App内搜索标签，手动筛选优质内容
2. 下载/截屏后放入 assets/douyin/{category}/ 目录
3. 运行 generate_html_snippets() 生成HTML引用
4. 在对应的攻略页面中引用素材

## 网站中引用素材的方法
每个攻略页面底部已预留素材展示区结构：
- 图片：<img> 标签 + onerror 占位回退
- 视频：<iframe> 嵌入抖音视频播放器
- 来源标注：<small> 标签注明抖音@博主昵称
"""

if __name__ == '__main__':
    scraper = DouyinScraper()
    scraper.run(max_per_tag=20)
