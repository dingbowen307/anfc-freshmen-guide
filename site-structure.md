# 安徽财经大学2026新生官网 - 完整架构设计

## 一、目录结构
```
anfc-freshmen-guide/
├── index.html                    # 首页（完整8大攻略卡片+搜索+留言）
├── css/
│   ├── style.css                 # 主样式文件（湖蓝+浅米白配色）
│   └── *.jpg                     # 页面使用的图片素材
├── js/
│   └── main.js                   # Swiper轮播+搜索索引+留言系统
├── assets/
│   ├── images/                   # 通用图片素材
│   │   ├── cover/                # 首页封面图
│   │   └── intro-1.jpg, map-2.jpg
│   ├── videos/                   # 视频素材（预留）
│   └── douyin/                   # 抖音采集素材
│       ├── arrival/              # 报到相关实拍
│       ├── dorm/                 # 宿舍实拍
│       ├── dining/               # 食堂美食实拍
│       ├── study/                # 学习相关实拍
│       └── campus/               # 校园环境实拍
├── pages/
│   ├── school-intro.html         # 学校简介
│   ├── campus-map.html           # 校区地图（东西校区+对比）
│   ├── departments.html          # 院系专业大全（11学院）
│   ├── regulations.html          # 校园规章制度
│   ├── contacts.html             # 官方渠道汇总
│   ├── arrival-guide.html        # 报到入学攻略
│   ├── dorm-life.html            # 宿舍生活攻略
│   ├── dining-guide.html         # 食堂美食攻略
│   ├── study-tips.html           # 学习备考攻略
│   ├── campus-services.html      # 校园便民服务
│   ├── transportation.html       # 出行&蚌埠攻略
│   ├── clubs.html                # 社团&课余攻略
│   └── pitfalls.html             # 避坑指南
├── scripts/                      # 工具脚本目录
│   └── douyin-scraper.py         # 抖音素材采集脚本（Python）
├── site-structure.md             # 本文件
├── DEPLOYMENT.md                 # 部署教程
└── assets/README.md              # 素材说明
```

## 二、页面架构思维导图

### 首页 (index.html)
- 导航栏（固定顶部）
  - 学校资讯下拉（简介/地图/院系/制度/渠道）
  - 新生攻略下拉（8大攻略全链接）
  - 常见问题 / 留言板
  - 搜索框
- 首屏英雄区
  - 标题+介绍+快速入口按钮
- 学校基础资讯板块（5个子页面入口卡片）
- 新生校园攻略板块（8大攻略左右图文卡片）
  - 每个卡片：左侧Swiper轮播图 / 右侧文字介绍+来源标注+链接
- 搜索功能
  - 13个索引条目覆盖所有页面
  - 快速搜索标签
- 常见问题手风琴（5个高频问题）
- 留言板（LocalStorage存储）
- 页脚（导航+声明）

### 学校官方资讯子页面（5个）
1. **school-intro.html** — 学校概况/校史时间线/校区分布/王牌专业/师资力量/校训
2. **campus-map.html** — 东西校区Tab切换/楼栋分布/两校区对比表
3. **departments.html** — 11个学院卡片/热门专业标签/转专业说明
4. **regulations.html** — 军训/宿舍管理/奖学金/挂科重修/请假流程
5. **contacts.html** — 官网链接/公众号/重要电话/辅导员获取方式

### 新生攻略子页面（8个）
1. **arrival-guide.html** — 报到流程/证件清单/行李建议/交通指引/实拍素材
2. **dorm-life.html** — 宿舍概况/各楼栋对比/水电收费/收纳技巧/实拍图集
3. **dining-guide.html** — Tab切换5个食堂/招牌菜品+价格/就餐时间
4. **study-tips.html** — 图书馆/选课避坑/考证时间表/自习地点/打印店
5. **campus-services.html** — 快递/医务/理发/澡堂/洗衣/校园卡/网络
6. **transportation.html** — 公交线路/高铁往返/周边商场/小吃街/周末去处
7. **clubs.html** — 社团类型/招新时间线/校园活动/建议
8. **pitfalls.html** — 军训/选课/兼职/校园贷/手机卡/二手书/消费/成绩

## 三、技术栈
- **HTML5** — 语义化结构
- **CSS3** — 自定义样式 + Bootstrap 5.3（网格+组件）
- **JavaScript** — 原生JS + Swiper.js（轮播）+ LocalStorage（留言）
- **图标** — Font Awesome 6.4

## 四、配色方案
- 主色：湖蓝 #1e88e5
- 辅助色：浅米白 #f8f9fa
- 强调色：橙色 #ff9800（学校资讯）、紫色 #9c27b0（宿舍）、绿色 #4caf50（报到）、红色 #f44336（避坑）
- 抖音专属色：#ff0050（标注来源用）

## 五、响应式断点
- 手机端：<768px（单列布局、缩小字体）
- 平板端：768-992px（双列布局）
- 电脑端：>992px（完整布局）
