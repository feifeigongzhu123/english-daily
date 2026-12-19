# 英语背单词（初中 / 高中）

> 外研版英语词汇听读工具，现拆分为两个独立应用  
> 作者：安得半日闲

本站现在是二选一入口页，两个应用完全独立，可以分别添加到手机主屏幕、各自保存学习记录和离线缓存：

| 应用 | 地址 | 词库 | 主题色 |
| --- | --- | --- | --- |
| 初中英语背单词 | `https://feifeigongzhu123.github.io/english-daily/junior/` | 2026 新版 5 册（七上、七下、八上、八下、九上），814 词 | 珊瑚橙 |
| 高中英语背单词 | `https://feifeigongzhu123.github.io/english-daily/senior/` | 2019 版 7 册（必修一至三、选择性必修一至四），2469 词 | 深海蓝 |

根地址 `https://feifeigongzhu123.github.io/english-daily/` 为入口页，点击卡片进入对应应用。

## 两个应用各自的功能

- **单词页**：单词、音标、词性、中文释义、例句、例句翻译、逐词配图；朗读模式 英 / 英例 / 英中 / 英中例（默认英中），单词重复 1/2/3 次，字母拼读（标准 / 疯狂）。
- **筛选与标记**：全部 / 不熟 / 已学会；每个单词可标记「不熟」或「已学会」，两者互斥。
- **词库页**：汇总本应用全部教材单词（不区分册），筛选后一键连播，边播边高亮；每行标注所属册与单元；列表分批渲染（先 200 条，底部「显示更多」）。
- **每日目标打卡**：设置每日词数，标记已学会达标后打卡；连续天数、累计天数、月历、里程碑徽章。
- **打卡分享**：根据当天学习内容生成口语化文案、今日收获和鼓励，支持复制、系统分享、保存分享图和「换个说法」。
- **自动播放**：本单元 / 整册连播 / 全部教材连播；循环播放期间申请屏幕常亮。
- **独立设置页**：紧凑布局、字体大小、例句翻译、词形变化、英语声音、朗读风格、播放范围、播放间隔、每日目标、跟读评分、重置记录等。
- **内置发音**：初中和高中词条均内置 Aria 英语发音和中文释义音频，优先离线播放；缺失内容回退系统语音。设置页可试听默认发音。
- **跟读练习**：一键录音 5 秒自动停止并回放，可选开启浏览器识别评分。
- **PWA**：两个应用各自有独立 manifest、Service Worker 缓存前缀（`english-junior-` / `english-senior-`）、本地存储前缀（`jct.` / `sct.`），可同时安装、互不影响。

## 本地预览

此项目为纯静态网站，无构建步骤。在项目根目录启动静态服务器：

```bash
python -m http.server 4173
```

- 入口页：`http://127.0.0.1:4173/`
- 初中：`http://127.0.0.1:4173/junior/`
- 高中：`http://127.0.0.1:4173/senior/`

## 目录结构

```text
english-daily/
├── index.html              入口页（初中 / 高中二选一）
├── manifest.webmanifest    入口页清单
├── sw.js                   退役的根 Service Worker（只清理旧缓存）
├── junior/                 初中英语背单词（独立应用）
│   ├── index.html
│   ├── manifest.webmanifest
│   ├── sw.js
│   ├── css/styles.css
│   ├── js/                 app.js、data-junior-2026.js、voice-pack.js、twemoji-map.js
│   └── icons/              icon-192.png、icon-512.png、apple-touch-icon.png
├── senior/                 高中英语背单词（独立应用）
│   ├── index.html
│   ├── manifest.webmanifest
│   ├── sw.js
│   ├── css/styles.css
│   ├── js/                 app.js、data-senior*.js、extra/examples/icons-*.js、voice-pack.js
│   └── icons/              icon-192.png、icon-512.png、apple-touch-icon.png
├── audio/                  两个应用共享的发音音频
│   ├── voices/aria/        英文 Aria 音频
│   ├── voices/zh/          中文释义音频
│   └── samples/            试听样例
├── icons/                  共享配图（words/ 新版初中配图、twemoji/ 逐词图标）
├── scripts/                构建与上传脚本
├── CHANGELOG.md
├── THIRD_PARTY_NOTICES.md
└── COPYRIGHT.md
```

## 部署

仓库：`https://github.com/feifeigongzhu123/english-daily`  
GitHub Pages：`https://feifeigongzhu123.github.io/english-daily/`

上传使用 `scripts/upload_voice_pack.py`（从 `~/.zcode/secrets/english-daily-token.txt` 读取 token）。脚本只上传有变化的文件，一次提交。

## 浏览器与语音说明

- 推荐 Edge / Chrome。
- 两个应用优先播放内置音频；只有缺少音频的内容才使用浏览器语音合成。
- 自动播放需要用户先点一次页面解锁声音；iOS Safari 对自动播放有系统限制。
- 跟读识别依赖浏览器 `SpeechRecognition`，不可用时自动转为录音回放。

## 版权与声明

- 词库、例句为学习整理与自编；教材原文版权归原出版社，本项目不提供课文原文功能。
- 新版初中配图来自公开页面整理，Twemoji 遵循 CC-BY 4.0，神经语音由 Microsoft Edge TTS 生成；详见 `THIRD_PARTY_NOTICES.md` 与 `COPYRIGHT.md`。
