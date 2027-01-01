"use strict";
const $ = selector => document.querySelector(selector);
const esc = value => String(value ?? "").replace(/[&<>"']/g, c => ({"&":"&amp;", "<":"&lt;", ">":"&gt;", '"':"&quot;", "'":"&#39;"}[c]));
const paths = {
  home: "M3 3h7v7H3zM14 3h7v7h-7zM3 14h7v7H3zM14 14h7v7h-7z",
  book: "M12 6C9 4 6 4 2 5v14q6-2 10 1 4-3 10-1V5q-6-2-10 1v14",
  review: "M3 11a9 9 0 1 1 2 7M3 4v7h6M12 7v5l3 2",
  arrow: "M4 12h16m-7-7 7 7-7 7",
  right: "m9 5 7 7-7 7",
  back: "M20 12H4m7-7-7 7 7 7",
  refresh: "M20 9a8 8 0 0 0-14-3L3 9m0-6v6h6m-5 6a8 8 0 0 0 14 3l3-3m0 6v-6h-6",
  play: "M6 4v16l14-8z",
  help: "M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0M9 9a3 3 0 0 1 6 0c0 2-3 2-3 5m0 3v.2",
  date: "M5 5h14q2 0 2 2v12q0 2-2 2H5q-2 0-2-2V7q0-2 2-2M7 3v4m10-4v4M3 11h18",
  chart: "M5 19v-5m7 5V4m7 15V9",
  list: "M9 6h12M9 12h12M9 18h12M3 6h1M3 12h1M3 18h1",
  search: "M18 10a7.5 7.5 0 1 1-15 0 7.5 7.5 0 1 1 15 0m-2 6 5 5",
  check: "m5 12 5 5L20 6",
  star: "m12 3 3 6 6 .9-4.5 4.7 1.2 6.2-5.7-3-5.7 3 1.2-6.2L3 9.9 9 9z",
  close: "m6 6 12 12M6 18 18 6",
  external: "M13 4h7v7m0-7-10 10m0-9H4v15h15v-6",
  copy: "M9 9h12v12H9zM5 15H3V3h12v2",
  code: "m7 6-6 6 6 6m10-12 6 6-6 6M14 4l-4 16",
  random: "M3 6h3c5 0 6 12 12 12h3m-4-4 4 4-4 4M3 18h3q2 0 4-3m4-6q2-3 4-3h3m-4-4 4 4-4 4",
  target: "M21 12a9 9 0 1 1-9-9m5 9a5 5 0 1 1-5-5m0 5 6-6m-1 1 1-4 1 2 3 1-4 2",
  terminal: "m4 5 7 7-7 7m9 0h7"
};
const icon = (name, size=18, solid=false) => `<svg aria-hidden="true" width="${size}" height="${size}" viewBox="0 0 24 24" fill="${solid?"currentColor":"none"}" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="${paths[name]}"/></svg>`;

function logo(key) {
  const letters = (label, x, y, size, color="white") => `<text x="${x}" y="${y}" font-family="Arial,sans-serif" font-size="${size}" fill="${color}" font-weight="bold">${label}</text>`;
  const snake = '<path d="M9 10V6q0-5 11-5t11 5v9q0 5-6 5H15q-7 0-7 7v2H6Q1 29 1 20q0-9 5-9h14v-1Z"/><circle cx="14" cy="6" r="1.6" fill="white"/>';
  const hex = (a,b,c,letter) => `<path fill="${a}" d="M20 0 38 10v20L20 40 2 30V10Z"/><path fill="${b}" d="M2 30 38 10v20L20 40Z"/><path fill="${c}" d="m20 20 18-10v20Z"/><path d="M27 15a9 9 0 1 0 0 10" stroke="white" stroke-width="5" fill="none"/>${letter}`;
  const logos = {
    c: hex("#77addb","#3675b5","#23588d",""),
    java: '<g fill="none" stroke-width="2.7" stroke-linecap="round"><path stroke="#df582a" d="M23 2C8 11 26 10 17 18m12-9c-11 6-1 6-6 10"/><path stroke="#34749a" d="M7 21q11 3 22 0l-3 10q-8 3-16 0zm22 2c10-4 7 6-1 6M5 35q13 5 27 0"/></g>',
    typescript: '<rect x="2" y="2" width="36" height="36" rx="4" fill="#3178c6"/>'+letters("TS",9,34,21),
    go: '<path d="M0 13h12M2 17h7M4 21h3" stroke="#0796b5" stroke-width="2"/>'+letters("Go",7,29,24,"#059bbc"),
    sql: '<path fill="#14897d" d="M5 9a15 6 0 0 1 30 0v22a15 6 0 0 1-30 0Z"/><path stroke="white" stroke-width="2" fill="none" d="M5 10c0 8 30 8 30 0M5 21c0 8 30 8 30 0"/>',
    bash: '<rect x="1" y="4" width="38" height="32" rx="6" fill="#233640"/><path stroke="#9de0ac" stroke-width="3" fill="none" d="m8 13 7 7-7 7m11 0h11"/>',
    powershell: '<path fill="#2564c5" d="M7 4h33l-7 32H0Z"/><path stroke="white" stroke-width="3" fill="none" d="m14 12 8 8-11 8m10 0h8"/>',
    cpp: hex("#669bd1","#075397","#113c71",letters("++",23,24,12)),
    csharp: hex("#ac6ac3","#6f268e","#4f1d76",letters("#",25,25,15)),
    python: `<g fill="#3378af">${snake}</g><g fill="#ffcc3e" transform="rotate(180 20 20)">${snake}</g>`,
    javascript: '<rect x="2" y="2" width="36" height="36" rx="4" fill="#f6d844"/>'+letters("JS",10,34,21,"#25232b"),
    rust: '<circle cx="20" cy="20" r="15.5" stroke="#2a2833" fill="none" stroke-width="4"/><circle cx="20" cy="20" r="18" stroke="#2a2833" fill="none" stroke-width="4" stroke-dasharray="3.2 3.084"/><path fill="#2a2833" d="M9 10h14q8 0 8 6 0 4-5 5 3 0 4 5h3v4h-8l-2-6q0-1-3-1h-2v3h3v4H8v-4h4V14H9zm9 4v5h4q5-3 0-5z" fill-rule="evenodd"/>'
  };
  return `<svg class="logo" aria-hidden="true" width="32" height="32" viewBox="0 0 40 40">${logos[key] || letters(key[0],6,33,33,"#493da8")}</svg>`;
}

const tracks = {
  basics:"基础语法", memory:"指针与内存", composite:"复合类型", funcs:"函数进阶", oop:"面向对象",
  resource:"资源管理", templates:"模板", stdlib:"标准库", concurrency:"并发编程", modern:"现代特性",
  advanced:"进阶专题", datastruct:"数据结构", errors:"错误处理", modules:"模块系统", functional:"函数式编程",
  engineering:"工程实践", eng:"工程实践", collections:"集合", generics:"泛型", linq:"LINQ", async:"异步编程",
  types:"类型系统", objects:"对象与数组", node:"Node.js", ownership:"所有权", enum:"枚举与匹配",
  aggregate:"分组聚合", joins:"多表查询", windows:"窗口函数",
  traits:"Trait", iterators:"迭代器", pointers:"智能指针", struct:"结构体", closures:"闭包"
};
const titles = {home:"今日训练", target:"快速摸底", book:"课程库", review:"复习清单"};
const states = {new:"未开始", passed:"已通过", retry:"待重练", review:"待复习"};
const topic = l => tracks[l.track] || l.track;
const num = l => String(l.number).padStart(2, "0");
const standard = l => l.standard.replace(/^cpp/,"C++").replace(/^py/,"Python ").replace(/^es/,"ES").replace(/^rs/,"Rust ").replace(/^cs/,"C# ");
const storage = {
  get(key) { try { return localStorage.getItem("lr."+key); } catch { return null; } },
  set(key,value) { try { localStorage.setItem("lr."+key,value); } catch { toast("无法保存草稿，请复制代码到本地。"); } }
};
let courses=window.COURSES, token="", progress=null, lang, page, current, selected, search="", track="", filter="";
let inFlight=false, toastTimer, diagnosticMode=false;
const pinned = l => storage.get("star."+l.id)==="1";
const draftKey = l => "draft."+l.id;
const info = l => progress?.lessons[l.id] || {state:"new", attempts:0};
const done = l => ["review","passed"].includes(info(l).state);
const queue = () => progress ? progress.plans[lang.key].map(id=>find(id)) : lang.lessons;
const find = id => lang.lessons.find(l=>l.id===id);
const route = l => (diagnosticMode ? "#drill/" : "#practice/")+lang.key+"/"+l.dir;
const samples = () => lang.diagnostic.map(find);
const nextSample = l => {
  const items=samples().filter(item=>item!==l);
  return items.find(item=>info(item).state==="new") || items.find(item=>!done(item));
};
const href = (target,key=lang.key) => "#"+target+"/"+key;
const local = () => token !== "";
const reviewItems = () => lang.lessons.filter(l=>pinned(l)||["review","retry"].includes(info(l).state));

function toast(message) {
  const box=$("#toast");
  box.textContent=message;
  box.hidden=false;
  clearTimeout(toastTimer);
  toastTimer=setTimeout(()=>box.hidden=true,2800);
}

function header() {
  $("nav").innerHTML=Object.entries(titles).filter(([key])=>key!=="target" || lang.diagnostic.length).map(([key,label])=>
    `<a href="${href(key)}" ${(page===key || (diagnosticMode && key==="target"))?'aria-current="page"':""}>${icon(key,17)}${label}${key==="review" && reviewItems().length ? '<small>'+reviewItems().length+'</small>':""}</a>`).join("");
  $("#mode").innerHTML=`<i class="${local()?"on":""}"></i>${local()?"环境检查":"静态模式"}`;
  $("#mode").title=local()?"本地模式 · 检查编译与测试环境":"静态模式 · 查看环境要求";
  $(".iconBtn").innerHTML=icon("help",21);
}

const order=["cpp","python","javascript","rust","csharp","c","java","go","typescript","sql","bash","powershell"];
const priority=c=>order.includes(c.key)?order.indexOf(c.key):order.length;

function languages() {
  return `<div class="languages">${courses.map(c=>
    `<a href="${href(page,c.key)}" ${c===lang?'aria-current="true"':""}>${logo(c.key)}<strong>${esc(c.name)}</strong><span>${c.lessons.length} 节</span></a>`
  ).join("")}</div>`;
}

function row(l, subtitle=topic(l)) {
  const state=info(l).state;
  return `<a class="row" href="${route(l)}">
    <span class="number ${state}">${done(l)?icon("check",16):num(l)}</span>
    <div><b>${esc(l.title)}</b><span>${esc(subtitle)} · ${esc(standard(l))}</span></div>
    ${pinned(l)?icon("star",16,true):""}<small class="${state}">${states[state]}</small>${icon("right",16)}
  </a>`;
}
function hero(l) {
  const status = info(l).state;
  const name = {review:"到期复习",retry:"继续挑战",new:"推荐练习",passed:"再练一次"}[status];
  return `<section class="hero">
    <div><div class="eyebrow"><strong>${icon("target",16)}${name}</strong><span>第 ${num(l)} 课</span> · ${esc(topic(l))}</div>
    <h2>${esc(l.title)}</h2><p>${esc(l.task)}</p>
    <div class="actions"><a class="primary" href="${route(l)}">${done(l)?"重新练习":status==="retry"?"继续练习":"开始练习"} ${icon("arrow",20)}</a>
    ${lang.lessons.length>1?`<button data-action="random">${icon("random")} 换一题</button>`:""}</div></div>
    <img src="assets/keyboard.svg" alt=""></section>`;
}

function home() {
  const list = queue();
  const lessons = lang.lessons;
  const passed = lessons.filter(done).length, percent=Math.round(100*passed/lessons.length);
  const next=selected||list[0]||lessons[0];
  const after = list.filter(l=>l!==next).slice(0,3);
  const stats = [
    ["练习次数", lessons.reduce((n,l)=>n+info(l).attempts,0)],
    ["待重练", lessons.filter(l=>info(l).state==="retry").length],
    ["待复习", lessons.filter(l=>info(l).state==="review").length]
  ];
  return `${hero(next)}
    <div class="dashboard">
      <section class="panel upcoming">
        <div class="heading"><h2>${icon("list",21)}接下来</h2><a href="${href("book")}">全部课程 ${icon("arrow",16)}</a></div>
        ${after.map(l=>row(l)).join("") || '<p class="empty">本轮没有其他待练课程了。</p>'}
      </section>
      <section class="panel progress">
        <div class="heading"><h2>${icon("chart",21)}学习进度</h2><span>${esc(lang.name)}</span></div>
        <div class="meter"><div class="ring" style="--pct:${percent}%"><b>${percent}%</b></div>
          <div><strong>${passed} <em>/ ${lessons.length}</em></strong><p>已通过课程</p></div></div>
        <div class="stats">${stats.map(([label,value])=>`<div><b>${value}</b>${label}</div>`).join("")}</div>
      </section>
    </div>`;
}

function library() {
  const options = [...new Set(lang.lessons.map(l=>l.track))];
  return `<section class="panel library"><div class="filters">
    <label>${icon("search",20)}<input type="search" id="query" aria-label="搜索课程" placeholder="搜索课程、关键词或编号" value="${esc(search)}"></label>
    <select id="track" aria-label="课程主题"><option value="">全部主题</option>${options.map(v=>`<option value="${esc(v)}" ${v===track?"selected":""}>${esc(tracks[v]||v)}</option>`).join("")}</select>
    <select id="filter" aria-label="学习状态"><option value="">全部状态</option>${Object.keys(states).map(v=>`<option value="${v}" ${filter===v?"selected":""}>${states[v]}</option>`).join("")}</select>
  </div><div id="matches"></div></section>`;
}
function matches() {
  const items=lang.lessons.filter(l=>(!track||l.track===track)&&(!filter||info(l).state===filter)&&
    [l.id,l.dir,topic(l),standard(l),l.title,l.task,...l.tags].join(" ").toLowerCase().includes(search.trim().toLowerCase()));
  $("#matches").innerHTML=items.map(l=>row(l)).join("") || '<p class="empty">没有找到相关课程。<button data-action="clear">清空筛选</button></p>';
}

function review() {
  const items=reviewItems();
  const future=lang.lessons.filter(l=>info(l).state==="passed"&&info(l).due&&!pinned(l)).sort((a,b)=>info(a).due.localeCompare(info(b).due));
  return `<section class="panel library">
    <div class="heading"><h2>${icon("review",20)}待练与收藏</h2><span>${items.length} 节</span></div>
    ${items.map(l=>row(l,pinned(l)?["已收藏",info(l).due].filter(Boolean).join(" · "):topic(l))).join("") ||
      `<div class="empty">${icon("check",28)}<h3>暂无待复习课程</h3><p>未通过、到期或收藏的练习会出现在这里。</p>
        <a class="primary" href="${route(queue()[0]||lang.lessons[0])}">去练习 ${icon("arrow")}</a></div>`}
    ${future.length?`<div class="heading"><h2>下次复习</h2></div>${future.map(l=>row(l,info(l).due)).join("")}`:""}
  </section>`;
}
function assessment() {
  const items=samples();
  const passed=items.filter(done).length;
  const weak=items.filter(l=>info(l).state==="retry");
  const next=nextSample(null);
  const summary=weak.length ? "建议回练 · "+weak.map(topic).join("、")
      : next ? "先独立完成下面几道题，卡住时可以跳过。"
      : "摸底题已全部通过。可以直接挑一个不熟悉的主题继续。";
  return `<section class="panel library assessment">
    <div class="heading"><h2>${icon("target",22)}${esc(lang.name)} 摸底</h2><span>已通过 ${passed} / ${items.length}</span></div>
    <div class="intro"><div><strong>${esc(summary)}</strong>
      <p>${local()?"按每题最近一次测试统计。点开题目可以回看笔记和前置课程。":"启动本地模式后，可自动记录结果并推荐薄弱主题。"}</p></div>
      <a class="primary" href="${next?route(next):href("book")}">${next?(next===items[0]&&!weak.length?"开始摸底":"继续摸底"):"选择主题"}${icon("arrow",17)}</a>
    </div>
    ${items.map(l=>row(l)).join("")}
  </section>`;
}

function exercise(l) {
  const missing=l.requires.map(find).filter(p=>p&&!done(p));
  const revisit=done(l);
  const draft=storage.get(draftKey(l));
  const previous=storage.get("passed."+l.id);
  const code=revisit ? storage.get("redo."+l.id)??l.starter : draft??l.starter;
  const prereqs=missing.length?`<p class="pre">建议先练 ${missing.map(p=>`<a href="${route(p)}">${esc(p.title)}</a>`).join("、")}</p>`:"";
  const back = diagnosticMode?"target":"home";
  const index = diagnosticMode ? samples().indexOf(l) : -1;
  const following = diagnosticMode ? samples()[index+1] : null;
  return `<div class="crumb"><a href="${href(back)}">${icon("back",16)} ${titles[back]}</a> / <a href="${href("book")}">${esc(lang.name)}</a> / ${diagnosticMode?"第 "+(index+1)+" 题":"第 "+num(l)+" 课"}
    ${diagnosticMode?`<a class="skip" href="${following?route(following):href("target")}">${following?"下一题":"查看结果"} ${icon("arrow",15)}</a>`:""}</div>
  <div class="workspace">
    <section class="panel task">
      <div class="heading"><span>${esc(topic(l))} · ${esc(standard(l))}</span><button data-action="pin" aria-pressed="${pinned(l)}">${icon("star",18,pinned(l))}${pinned(l)?"已收藏":"收藏"}</button></div>
      <h1>${esc(l.title)}</h1><p>${esc(l.task)}</p>${prereqs}
      <div class="tags">${l.tags.map(t=>`<span>${esc(t)}</span>`).join("")}</div>
      <details open><summary>测试用例</summary><pre>${esc(l.test.trim())}</pre></details>
      <details><summary>参考示例</summary><pre>${esc(l.example.trim())}</pre></details>
      <a class="notes" href="${esc(l.notes)}" target="_blank" rel="noopener">${icon("book")}阅读课程笔记 ${icon("external",15)}</a>
    </section>
    <section class="editor">
      <div class="editbar"><b>${icon("code")} ${esc(l.file)}</b>
        ${previous!==null ? '<button data-action="previous">上次答案</button>':""}
        <button data-action="reset" title="恢复题目骨架">${icon("refresh",15)} 重置</button>
        <button data-action="copy" title="复制代码" aria-label="复制代码">${icon("copy",16)}</button>
      </div>
      <div class="codearea"><pre id="numbers" aria-hidden="true"></pre><textarea aria-label="练习代码" id="code" wrap="off" spellcheck="false" autocapitalize="off" autocomplete="off">${esc(code)}</textarea></div>
      <div class="runbar"><span>${local()?"Ctrl + Enter · 本机执行":"仅保存在此浏览器"}</span>
        <button class="primary" id="run" data-action="${local()?"run":"help"}">${icon("play",15,true)} ${local()?"运行测试":"开启本地测试"}</button>
      </div>
      <div class="console" role="status" aria-live="polite"><b>${icon("terminal")} 运行结果</b>
        <p>${!local()?"静态模式支持写草稿和查看示例。启动本地服务后可运行测试。":revisit?"已通过本课。试着不看旧答案，再独立写一遍。":"补完 TODO 后运行测试，查看断言结果。"}</p>
      </div>
    </section>
  </div>`;
}

function updateEditor(save=true) {
  const code=$("#code");
  $("#numbers").textContent=code.value.split("\n").map((_,i)=>i+1).join("\n");
  $("#numbers").scrollTop=code.scrollTop;
  if(save) storage.set(done(current)?"redo."+current.id:draftKey(current), code.value);
}
function bindEditor() {
  const code=$("#code");
  updateEditor(false);
  code.oninput=()=>updateEditor();
  code.onscroll=()=>$("#numbers").scrollTop=code.scrollTop;
  code.onkeydown=e=>{
    if (e.key==="Enter"&&(e.ctrlKey||e.metaKey)) {
      e.preventDefault();
      $("#run").click();
    } else if(e.key==="Tab"&&!e.shiftKey) {
      e.preventDefault();
      code.setRangeText("    ",code.selectionStart,code.selectionEnd,"end");
      updateEditor();
    } else if(e.key==="Enter"&&!e.shiftKey&&!e.isComposing) {
      const line=code.value.slice(0,code.selectionStart).split("\n").pop();
      const indent=line.match(/^\s*/)[0]+(/[:{]\s*$/.test(line)?"    ":"");
      e.preventDefault();
      code.setRangeText("\n"+indent,code.selectionStart,code.selectionEnd,"end");
      updateEditor();
    }
  };
}

function render() {
  const [view, key, dir]=location.hash.slice(1).split("/");
  lang=courses.find(c=>c.key===(key||storage.get("lang"))) || courses[0];
  storage.set("lang",lang.key);
  current=["practice","drill"].includes(view)?lang.lessons.find(l=>l.dir===dir):null;
  diagnosticMode=lang.diagnostic.length>0 && (view==="target" || (view==="drill" && samples().includes(current)));
  page=current?"practice":Object.hasOwn(titles,view)?view:"home";
  if(page==="target"&&!diagnosticMode) page="book";
  header();
  document.title=(current?.title||titles[page])+" · "+lang.name+" · LangRehab";
  const now = new Date();
  const date = now.toLocaleDateString("zh-CN",{month:"long",day:"numeric",weekday:"long"}).replace("星期","  星期");
  if(current) {
    $("#app").innerHTML=exercise(current);
    bindEditor();
  } else {
    $("#app").innerHTML=`<div class="title"><h1>${titles[page]}</h1><span>${icon("date",17)}${esc(date)}</span></div>
      ${languages()}${page==="home"? home() : page==="book"?library():page==="target"?assessment():review()}`;
    if(page==="book") {
      matches();
      $("#query").oninput=e=>{search=e.target.value;matches();};
      $("#track").onchange=e=>{track=e.target.value;matches();};
      $("#filter").onchange=e=>{filter=e.target.value;matches();};
    }
  }
}

function showDialog(title, body, confirm) {
  const dialog=$("#dialog");
  dialog.innerHTML=`<div class="heading"><h2>${title}</h2><button aria-label="关闭" data-action="close">${icon("close",20)}</button></div>
    ${body}${confirm?'<div class="actions"><button data-action="close">取消</button><button class="primary" id="confirm">确定</button></div>':""}`;
  if(confirm) $("#confirm").onclick=()=>{ dialog.close(); confirm(); };
  dialog.showModal();
}
function help() {
  showDialog("如何使用 LangRehab", `
    <p>选择语言，先凭记忆补完代码。卡住时展开测试用例和参考示例，或打开课程笔记。可以随时跳到任意一课。</p>
    ${local()?'<h3>本地模式已连接</h3>':'<h3>开启本地测试</h3><p>在项目根目录运行以下命令，然后打开终端显示的网址。</p><pre>python rehab.py</pre><p>静态页和本机地址的草稿各自保存，切换前请复制需要的代码。</p>'}
    <p>运行测试会以你的系统权限在本机执行代码，仅运行可信内容。网页提交写入 .rehab，不会覆盖原课程。</p>
    <h3>复习计划</h3><p>首次通过后，按 1、3、7、14、30 天的间隔复习。到期后再通过才会延长间隔，失败的题会优先出现。收藏可以随时加入复习清单。</p>
    <p>只在本机保存进度和草稿。按 Ctrl + Enter 或 ⌘ + Enter 运行测试。</p>`);
}

const reports=new Map();
let checking=false;
function doctor() {
  if (!local()) {
    showDialog("环境检查 · 静态模式", `
      <p>静态页无法访问本机工具。请在项目目录运行以下命令，再从终端显示的地址打开训练页。</p>
      <pre>python rehab.py</pre>
      <h3>${esc(lang.name)} 运行要求</h3><p>${esc(lang.setup)}</p>
      <p>也可直接在终端试运行首课参考答案。</p>
      <pre>python rehab.py doctor --lang ${esc(lang.key)} --full</pre>`);
    return;
  }
  showDialog("本机环境检查", `<div id="doctor">
    <p>代码在运行服务的电脑上执行。检查版本只读取工具信息，试运行会在临时目录测试首课参考答案，不计入进度。首次编译可能需要下载依赖。</p>
    <div class="checks"><button class="primary" data-action="checkAll">${icon("refresh",16)}检查全部版本</button>
      <span role="status" id="checkStatus"></span></div>
    <div id="reports"></div>
  </div>`);
  const list=$("#reports");
  for(const c of [lang,...courses.filter(item=>item!==lang)]) {
    const row=document.createElement("section");
    row.dataset.key=c.key;
    row.innerHTML=`${logo(c.key)}<div><b>${esc(c.name)}</b><span></span><div class="details"></div></div>
      <button aria-label="试运行 ${esc(c.name)}">试运行</button>`;
    row.querySelector("button").onclick=()=>probe([c],true);
    list.append(row);
    reportRow(row,c);
  }
  if (checking) setChecking(true);
  else if (!inFlight && !reports.has(lang.key)) probe([lang],false);
}

function reportRow(row,c) {
  const report=reports.get(c.key);
  const label=row.querySelector("span");
  label.textContent=!report?"待检查":!report.ok?"需要处理":report.full?"试运行通过":"版本通过";
  label.className=!report?"":report.ok?"ready":"problem";
  row.querySelector(".details").innerHTML=`<p>${esc(report?.versions.join(" · ")||c.setup)}</p>
    ${report && !report.ok?`<pre>${esc(report.issues.join("\n"))}</pre>${report.versions.length?`<p>${esc(c.setup)}</p>`:""}`:""}`;
}
function setChecking(value, message="正在检查…") {
  checking=value;
  if (!$("#doctor")) return;
  $("#checkStatus").textContent=message;
  document.querySelectorAll("#doctor button").forEach(button=>button.disabled=value);
}
async function probe(items,full) {
  if(checking || inFlight) return toast("请等待本次运行结束。");
  const list=$("#reports");
  let message="";
  try {
    for(const c of items) {
      if(!$("#dialog").open || !list.isConnected) break;
      setChecking(true,(full?"正在试运行 ":"正在检查 ")+c.name+"…");
      const response=await fetch("/api/doctor",{
        method:"POST", headers:{"Content-Type":"application/json","X-Rehab":token},
        body:JSON.stringify({lang:c.key,full})
      });
      const report=await response.json();
      if(!response.ok) throw Error(report.error);
      reports.set(c.key,report);
      const row=[...document.querySelectorAll("#reports section")].find(r=>r.dataset.key===c.key);
      if(row) reportRow(row,c);
    }
  } catch(e) {
    message=e instanceof TypeError?"无法连接本机服务":e.message;
  } finally {
    setChecking(false,message);
  }
}

async function run() {
  if(checking) return toast("环境检查进行中，请稍后运行。");
  if(!local()||inFlight) return;
  const l=current, code=$("#code"), button=$("#run"), output=$(".console");
  const value=code.value;
  const redo=done(l);
  inFlight=button.disabled=code.readOnly=true;
  button.textContent="运行中…";
  output.innerHTML="<p>正在运行测试，首次编译或准备依赖可能需要一些时间。</p>";
  try {
    const response=await fetch("/api/run",{
      method:"POST", headers:{"Content-Type":"application/json","X-Rehab":token},
      body:JSON.stringify({id:l.id,code:value})
    });
    const result=await response.json();
    if(!response.ok) throw Error(result.error);
    progress=result.progress;
    if(!redo || result.phase==="test") storage.set(draftKey(l),value);
    if(result.ok) {
      storage.set("passed."+l.id,value);
      storage.set("redo."+l.id,l.starter);
    }
    header();
    if(current!==l || !output.isConnected) {
      if(!current) render();
      toast(l.title+(result.ok?" · 测试通过":" · 未通过"));
      return;
    }
    const next=diagnosticMode?nextSample(l):queue()[0];
    const back=diagnosticMode?"target":"home";
    const labels={build:"编译失败", configure:"环境配置失败", environment:"运行环境异常", timeout:"运行超时", test:"测试未通过"};
    output.innerHTML=result.ok?
      `<b class="success">${icon("check")}测试通过</b><p>下次复习 · ${esc(info(l).due)}</p>
        <a href="${next?route(next):href(back)}">${next?(diagnosticMode?"下一题 · ":"下一课 · ")+esc(next.title):diagnosticMode?"查看摸底结果":"回到今日训练"} ${icon("arrow",16)}</a>`:
      `<b class="failure">${esc(labels[result.phase]||"运行失败")}</b><pre>${esc(result.output||"请检查代码后重试。")}</pre>${result.phase==="test"?"":'<button class="diagnose" data-action="doctor">检查本机环境 →</button>'}`;
  } catch(e) {
    output.textContent="无法运行。"+(e instanceof TypeError?"请检查本地服务是否已启动。":e.message);
  } finally {
    inFlight=button.disabled=code.readOnly=false;
    button.innerHTML=icon("play",15,true)+" 运行测试";
  }
}

async function copyCode(){
  try { await navigator.clipboard.writeText($("#code").value); toast("已复制代码"); }
  catch { $("#code").select(); toast("已选中代码，请按 Ctrl + C 复制"); }
}
const actions={
  help,run,doctor,checkAll:()=>probe(courses,false),copy:copyCode,
  close:()=>$("#dialog").close(),
  pin:()=>{
    storage.set("star."+current.id,pinned(current)?"0":"1");
    const btn=$('[data-action="pin"]');
    btn.setAttribute("aria-pressed",pinned(current));
    btn.innerHTML=icon("star",18,pinned(current))+(pinned(current)?"已收藏":"收藏");
    header();
  },
  reset:()=>showDialog("重置当前练习？","<p>当前草稿将替换为原始练习骨架。已记录的进度会保留。</p>",()=>{
    $("#code").value=current.starter;
    updateEditor();
    $(".console").textContent="已恢复练习骨架。";
  }),
  previous:()=>showDialog("载入上次答案？","<p>本次重练的草稿会被替换。</p>",()=>{
    $("#code").value=storage.get("passed."+current.id)??storage.get(draftKey(current))??current.starter; updateEditor();
  }),
  random:()=>{
    const except=selected||queue()[0]||lang.lessons[0];
    const pool=lang.lessons.filter(l=>l!==except);
    selected=pool[Math.floor(Math.random()*pool.length)];
    render();
  },
  clear:()=>{search=track=filter=""; render();}
};
document.addEventListener("click",e=>{
  const action=e.target.closest("button")?.dataset.action;
  if(inFlight && ["reset","previous","run"].includes(action)) return toast("请等待本次运行结束。");
  if(action && Object.hasOwn(actions,action)) actions[action]();
});
window.addEventListener("hashchange",()=>{
  const prev=lang;
  selected=null;
  if(location.hash.split("/")[1]!==prev?.key) search=track=filter="";
  if($("#dialog").open) $("#dialog").close();
  render();
  window.scrollTo(0,0);
});
async function start() {
  if(location.hostname==="127.0.0.1") {
    try {
      const response=await fetch("/api/session",{headers:{"X-Rehab":"workbench"}});
      if(response.ok) {
        const session=await response.json();
        ({token,progress,courses}=session);
      }
    } catch { toast("无法连接本机服务，已切换到静态模式。"); }
  }
  courses.sort((a,b)=>priority(a)-priority(b));
  render();
}
window.addEventListener("focus",async()=>{
  if(!local()||inFlight||current) return;
  try {
    const resp=await fetch("/api/progress");
    if(resp.ok) {
      const updated=await resp.json();
      if(!current&&JSON.stringify(progress)!==JSON.stringify(updated)) {
        progress=updated;
        render();
      }
    }
  } catch { toast("本机服务连接中断"); }
});
start();
