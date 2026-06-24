// ===== 安徽财经大学2026新生指南 - 主要脚本 =====

document.addEventListener('DOMContentLoaded', () => {
  // 初始化所有Swipers
  const swipers = document.querySelectorAll('.swiper-arrival, .swiper-dorm, .swiper-food, .swiper-study, .swiper-svc, .swiper-trans, .swiper-club');
  swipers.forEach(el => {
    new Swiper(el, {
      loop: true,
      autoplay: { delay: 3000, disableOnInteraction: false },
      pagination: { el: el.querySelector('.swiper-pagination') || null, clickable: true }
    });
  });

  // 渲染留言
  renderMessages();
});

// ===== 搜索索引 =====
const searchIndex = [
  // 学校资讯
  { k:'学校简介 校史 校区 师资 王牌专业 校训', t:'学校简介', u:'pages/school-intro.html', cat:'学校资讯' },
  { k:'校区地图 东校 西校 教学楼 图书馆 位置', t:'校区地图', u:'pages/campus-map.html', cat:'学校资讯' },
  { k:'院系 专业 学院 会计 金融 经济 法学 招生', t:'院系专业大全', u:'pages/departments.html', cat:'学校资讯' },
  { k:'制度 军训 宿舍管理 奖学金 挂科 重修 请假 规定', t:'校园规章制度', u:'pages/regulations.html', cat:'学校资讯' },
  { k:'官方 公众号 电话 教务处 辅导员 迎新', t:'官方渠道汇总', u:'pages/contacts.html', cat:'学校资讯' },
  // 新生攻略
  { k:'报到 入学 录取通知书 证件 行李 接站 流程', t:'报到入学攻略', u:'pages/arrival-guide.html', cat:'新生攻略' },
  { k:'宿舍 住宿 上床下桌 空调 卫浴 水电 收纳', t:'宿舍生活攻略', u:'pages/dorm-life.html', cat:'新生攻略' },
  { k:'食堂 美食 吃饭 窗口 菜品 物价 就餐 早餐 午餐 晚餐', t:'食堂美食攻略', u:'pages/dining-guide.html', cat:'新生攻略' },
  { k:'学习 图书馆 自习 选课 考证 四六级 打印 考研 考试', t:'学习备考攻略', u:'pages/study-tips.html', cat:'新生攻略' },
  { k:'快递 医务 理发 澡堂 洗衣 校园卡 上网 校园网 超市', t:'校园便民服务', u:'pages/campus-services.html', cat:'新生攻略' },
  { k:'出行 公交 高铁 火车 商场 万达 小吃街 周末 蚌埠', t:'出行&蚌埠攻略', u:'pages/transportation.html', cat:'新生攻略' },
  { k:'社团 学生会 招新 运动会 活动 课余', t:'社团&课余攻略', u:'pages/clubs.html', cat:'新生攻略' },
  { k:'避坑 骗局 踩坑 兼职 校园贷 陷阱 经验 反诈 消费', t:'避坑指南', u:'pages/pitfalls.html', cat:'新生攻略' },
];

function performSearch() {
  const q = (document.getElementById('searchKeyword')?.value || document.getElementById('searchInput')?.value || '').trim();
  const box = document.getElementById('searchResults');
  if (!box) return;
  if (!q) { box.innerHTML = ''; return; }

  const hits = searchIndex.filter(x => x.k.includes(q));

  if (hits.length) {
    box.innerHTML = hits.map(x =>
      `<div class="alert alert-primary d-flex justify-content-between align-items-center fade-in-up">
        <div><span class="badge bg-info me-2">${x.cat}</span><strong>${x.t}</strong></div>
        <a href="${x.u}" class="btn btn-sm btn-outline-primary">查看 <i class="fas fa-arrow-right ms-1"></i></a>
      </div>`
    ).join('');
  } else {
    box.innerHTML = '<div class="alert alert-warning"><i class="fas fa-search me-2"></i>未找到相关内容，试试其他关键词？建议搜：宿舍、食堂、报到、选课、考证、快递</div>';
  }
}

function quickSearch(v) {
  const i = document.getElementById('searchKeyword');
  if (i) { i.value = v; performSearch(); }
}

// ===== 留言板 =====
function submitMessage(e) {
  e.preventDefault();
  const name = document.getElementById('name').value.trim();
  const topic = document.getElementById('topic').value.trim();
  const message = document.getElementById('message').value.trim();
  if (!name || !topic || !message) return;

  const list = JSON.parse(localStorage.getItem('anfcMessages') || '[]');
  list.unshift({ name, topic, message, time: new Date().toLocaleString('zh-CN') });
  localStorage.setItem('anfcMessages', JSON.stringify(list.slice(0, 50)));
  e.target.reset();
  renderMessages();
}

function renderMessages() {
  const list = document.getElementById('messageList');
  if (!list) return;
  const data = JSON.parse(localStorage.getItem('anfcMessages') || '[]');
  list.innerHTML = data.length
    ? data.map(m => `<div class="card mb-3 fade-in-up"><div class="card-body"><div class="d-flex justify-content-between"><strong>${m.topic}</strong><small class="text-muted">${m.time}</small></div><div class="text-muted small mb-2">👤 ${m.name}</div><p class="mb-0">${m.message}</p></div></div>`).join('')
    : '<div class="text-muted text-center py-3">暂无留言，欢迎提问！👋</div>';
}

// ===== 回到顶部按钮（动态创建）=====
document.addEventListener('DOMContentLoaded', () => {
  const btn = document.createElement('button');
  btn.innerHTML = '<i class="fas fa-arrow-up"></i>';
  btn.className = 'btn btn-primary rounded-circle';
  btn.style.cssText = 'position:fixed;bottom:30px;right:30px;width:45px;height:45px;z-index:999;display:none;box-shadow:0 4px 12px rgba(0,0,0,.2)';
  btn.onclick = () => window.scrollTo({ top: 0, behavior: 'smooth' });
  document.body.appendChild(btn);
  window.addEventListener('scroll', () => { btn.style.display = window.scrollY > 500 ? 'block' : 'none'; });
});
