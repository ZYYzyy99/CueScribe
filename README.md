# CueScribe

> **Local-first lecture audio transcription & context-injected note workspace.**  
> 本地 GPU 课堂音频转写 × 课件自动提词注入 × 大模型目标导向笔记 × 双栏溯源回放。

## ✨ 核心理念

传统语音转写工具在大学课堂场景下有两个核心痛点：**专业术语听错**、**逐字稿废话多且不贴合复习目的**。  
**CueScribe** 采用 **「本地 GPU 转写 + 云端大模型 API 理解」** 的混合架构（针对 Windows 11 + NVIDIA GPU 如 RTX 4060 优化），并支持零前端编译的一键启动：

1. **课件 PPT/PDF 自动提词（两阶段提示词注入）**
   - 拖入本节课的 PPT/PDF，自动提取标题、公式名、英文术语与课程大纲。
   - **注入点 1（本地 ASR）**：转为术语热词 / `initial_prompt` 喂给本地 Whisper，显著降低专业词误识别。
   - **注入点 2（云端 LLM）**：作为上下文纠错词典，结合你的“记录目的”重构结构化笔记。
2. **课程档案（Course Profile）复用**
   - 按课程建档（学科、语言偏好、默认记录目的），每次上传课件自动沉淀并累积专属术语库。
3. **两栏对照 + 音频溯源回放**
   - 左侧为 LLM 按目的重构的精华笔记（Markdown + LaTeX），右侧为带时间戳的原始逐字稿。
   - 点击左侧笔记中的时间戳锚点 `[[MM:SS]]`，直接跳转原音频对应秒数播放并高亮原话，避免模型“脑补”曲解老师原意。

---

## 🏗️ 架构与目录结构

```text
CueScribe/
├── backend/                # FastAPI 后端（本地 ASR + 课件解析 + LLM API + 持久化）
│   ├── main.py             # 服务入口与 API 路由
│   ├── config.py           # 环境变量与本地配置
│   ├── schemas.py          # Pydantic 数据模型
│   ├── storage.py          # 课程档案与课次记录本地存储
│   ├── doc_parser.py       # PPTX / PDF 文本提取
│   ├── asr_engine.py       # 本地 ASR 封装（默认 faster-whisper，预留 FunASR）
│   └── llm_service.py      # 课件提词 & 目标导向笔记生成
├── frontend/               # 零编译现代 Web 前端（FastAPI 直接托管）
│   ├── index.html
│   ├── css/style.css
│   └── js/                 # api.js / courses.js / player.js / app.js
├── data/                   # 本地数据目录（音频、档案、笔记，已加入 .gitignore）
├── requirements.txt
├── .env.example
└── start.bat               # Windows 一键启动脚本
```

---

## 🚀 快速开始（规划）

```bash
# 1. 创建虚拟环境并安装依赖
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt

# 2. 复制并填写环境变量
copy .env.example .env

# 3. 启动本地服务
start.bat
```

---

## 🗺️ Roadmap

- [x] **v0.1**：项目仓库初始化与前后端代码骨架搭建
- [ ] **v0.2**：课程档案（Course Profile）管理 + PPT/PDF 拖拽自动提词
- [ ] **v0.3**：本地 RTX 4060 `faster-whisper` 离线转写（热词注入 + VAD + SSE 进度）
- [ ] **v0.4**：云端 LLM API 目标导向笔记生成 + 双栏对照与音频溯源回放
- [ ] **v2.0 (Future)**：流式实时课堂录音 / 网课内录 + FunASR 双引擎切换
