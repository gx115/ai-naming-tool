<div align="center">

# 🌟 AI 智能取名器

**基于 DeepSeek 大模型的智能取名工具，融合传统文化与现代 AI 技术**

[![FastAPI](https://img.shields.io/badge/FastAPI-0.115+-009688?style=flat-square&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Vue.js](https://img.shields.io/badge/Vue.js-3.x-4FC08D?style=flat-square&logo=vue.js)](https://vuejs.org/)
[![LangChain](https://img.shields.io/badge/LangChain-DeepSeek-1a1a2e?style=flat-square)](https://langchain.com/)
[![License](https://img.shields.io/badge/License-Apache%202.0-blue.svg?style=flat-square)](LICENSE)

</div>

---

## 📖 目录

- [功能特性](#-功能特性)
- [系统架构](#-系统架构)
- [技术栈](#-技术栈)
- [快速启动](#-快速启动)
- [环境变量配置](#-环境变量配置)
- [API 文档](#-api-文档)
- [项目结构](#-项目结构)
- [页面展示](#-页面展示)
- [开发指南](#-开发指南)
- [许可证](#-许可证)

---

## ✨ 功能特性

| 功能 | 描述 |
|------|------|
| 🤖 AI 智能取名 | 基于 DeepSeek 大模型，根据姓氏、性别、风格生成名字 |
| 📝 详细解析 | 每个名字附带寓意、出处、五行属性、评分 |
| 🎨 多种风格 | 支持古风、现代、英文三种风格 |
| 🔄 换一批功能 | 不满意可随时刷新，获取新推荐 |
| 🔐 用户认证 | JWT Token 认证，保障接口安全 |
| 📱 响应式设计 | 完美适配桌面端和移动端 |

---

## 🏗️ 系统架构

```
┌─────────────────────────────────────────────────────────────────┐
│                         用户浏览器                               │
└──────────────────────────────┬──────────────────────────────────┘
                               │ HTTP/HTTPS
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                    Vue 3 前端应用 (Port: 5173)                   │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌──────────────┐   │
│  │ Login.vue │  │Register  │  │Naming.vue│  │ Vue Router   │   │
│  │   登录页  │  │  注册页   │  │  取名页   │  │  + Axios     │   │
│  └──────────┘  └──────────┘  └──────────┘  └──────────────┘   │
└──────────────────────────────┬──────────────────────────────────┘
                               │ REST API (Axios)
                               ▼
┌─────────────────────────────────────────────────────────────────┐
│                  FastAPI 后端服务 (Port: 8000)                    │
│  ┌──────────────────────────────────────────────────────────┐  │
│  │                    API Endpoints                          │  │
│  │  POST /api/register    - 用户注册                         │  │
│  │  POST /api/login       - 用户登录 (JWT)                   │  │
│  │  POST /api/generate-name - AI 生成名字 🔒                 │  │
│  │  POST /api/refresh-names - 换一批名字 🔒                  │  │
│  └──────────────────────────────────────────────────────────┘  │
│                              │                                  │
│  ┌─────────────┐  ┌──────────┴──────────┐  ┌───────────────┐  │
│  │   auth.py   │  │    main.py          │  │  database.py  │  │
│  │ JWT 认证    │  │    业务逻辑          │  │  SQLAlchemy   │  │
│  └─────────────┘  └──────────┬──────────┘  └───────┬───────┘  │
│                              │                      │          │
│                              ▼                      ▼          │
│  ┌─────────────────────┐  ┌─────────────────────────────────┐ │
│  │  LangChain DeepSeek │  │        SQLite Database          │ │
│  │    AI 大模型调用     │  │         naming.db               │ │
│  └─────────────────────┘  └─────────────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
```

### 请求流程

```
用户操作 → Vue Router 守卫检查 Token
    ↓
无 Token → 跳转登录页
    ↓
有 Token → Axios 拦截器添加 Authorization Header
    ↓
FastAPI 验证 JWT Token
    ↓
调用 DeepSeek API 生成名字
    ↓
返回结果 → Vue 渲染展示
```

---

## 🛠️ 技术栈

<table>
<tr>
<td><strong>前端</strong></td>
<td>
<img src="https://img.shields.io/badge/Vue%203-Composition%20API-4FC08D?style=flat-square&logo=vue.js" />
<img src="https://img.shields.io/badge/Vite-6.x-646CFF?style=flat-square&logo=vite" />
<img src="https://img.shields.io/badge/Vue%20Router-4.x-4FC08D?style=flat-square" />
<img src="https://img.shields.io/badge/Axios-HTTP-5A29E4?style=flat-square" />
</td>
</tr>
<tr>
<td><strong>后端</strong></td>
<td>
<img src="https://img.shields.io/badge/FastAPI-0.115+-009688?style=flat-square&logo=fastapi" />
<img src="https://img.shields.io/badge/LangChain-AI%20Framework-1a1a2e?style=flat-square" />
<img src="https://img.shields.io/badge/DeepSeek-V4%20Pro-0066FF?style=flat-square" />
<img src="https://img.shields.io/badge/SQLAlchemy-ORM-CC2927?style=flat-square" />
</td>
</tr>
<tr>
<td><strong>数据库</strong></td>
<td>
<img src="https://img.shields.io/badge/SQLite-Embedded-003B57?style=flat-square&logo=sqlite" />
</td>
</tr>
<tr>
<td><strong>认证</strong></td>
<td>
<img src="https://img.shields.io/badge/JWT-Token-000000?style=flat-square" />
<img src="https://img.shields.io/badge/OAuth2-Standard-4285F4?style=flat-square" />
<img src="https://img.shields.io/badge/bcrypt-Password%20Hash-CC2927?style=flat-square" />
</td>
</tr>
</table>

---

## 🚀 快速启动

### 前置要求

- Python 3.9+
- Node.js 18+
- DeepSeek API Key（[获取地址](https://platform.deepseek.com/)）

### 1. 克隆项目

```bash
git clone https://github.com/your-username/ai-naming-tool.git
cd ai-naming-tool
```

### 2. 启动后端

```bash
# 进入后端目录
cd backend

# 创建虚拟环境（推荐）
python -m venv venv

# 激活虚拟环境
# Windows
venv\Scripts\activate
# macOS/Linux
source venv/bin/activate

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env 文件，填入你的 DEEPSEEK_API_KEY

# 启动服务
python main.py
```

后端服务启动在 `http://localhost:8000`

### 3. 启动前端

```bash
# 新开终端，进入前端目录
cd frontend

# 安装依赖
npm install

# 配置环境变量（可选）
cp .env.example .env

# 启动开发服务器
npm run dev
```

前端服务启动在 `http://localhost:5173`

### 4. 访问应用

打开浏览器访问 `http://localhost:5173`

**默认测试账号：**
- 用户名：`admin`
- 密码：`123456`

---

## ⚙️ 环境变量配置

### 后端 `.env`

```bash
# DeepSeek API 密钥（必填）
DEEPSEEK_API_KEY=sk-xxxxxxxxxxxxxxxxxxxxxxxx

# JWT 密钥（必填，请使用随机生成的密钥）
SECRET_KEY=your-super-secret-key-here

# Token 过期时间（分钟）
ACCESS_TOKEN_EXPIRE_MINUTES=30

# 数据库地址
DATABASE_URL=sqlite:///./naming.db
```

### 前端 `.env`（可选）

```bash
# 后端 API 地址
VITE_API_BASE_URL=http://localhost:8000
```

---

## 📡 API 文档

启动后端后，访问 `http://localhost:8000/docs` 查看 Swagger 交互式文档。

### 接口列表

| 方法 | 路径 | 描述 | 认证 |
|------|------|------|------|
| `POST` | `/api/register` | 用户注册 | ❌ |
| `POST` | `/api/login` | 用户登录 | ❌ |
| `POST` | `/api/generate-name` | AI 生成名字 | ✅ |
| `POST` | `/api/refresh-names` | 换一批名字 | ✅ |
| `GET` | `/api/me` | 获取当前用户 | ✅ |

### 请求示例

#### 生成名字

```bash
curl -X POST "http://localhost:8000/api/generate-name" \
  -H "Authorization: Bearer <your-token>" \
  -H "Content-Type: application/json" \
  -d '{
    "surname": "张",
    "gender": "男",
    "style": "古风",
    "extra_info": "希望包含水相关的字"
  }'
```

#### 响应示例

```json
{
  "names": [
    {
      "name": "张清源",
      "analysis": "清澈如水，源远流长",
      "details": {
        "meaning": "清指清澈，源指源头，寓意品性高洁",
        "origin": "出自《诗经》'泾以渭浊，湜湜其沚'",
        "wuxing": "水水相扶",
        "score": 96
      }
    },
    // ... 更多名字
  ]
}
```

---

## 📁 项目结构

```
ai-naming-tool/
├── backend/                    # 后端 FastAPI 项目
│   ├── main.py                # 入口文件 & API 路由
│   ├── models.py              # 数据库模型 & Pydantic 模型
│   ├── auth.py                # JWT 认证逻辑
│   ├── database.py            # 数据库连接配置
│   ├── requirements.txt       # Python 依赖
│   ├── .env.example           # 环境变量示例
│   └── .gitignore
│
├── frontend/                   # 前端 Vue3 项目
│   ├── src/
│   │   ├── router/
│   │   │   └── index.js       # Vue Router 配置 & 路由守卫
│   │   ├── services/
│   │   │   └── request.js     # Axios 实例 & 拦截器
│   │   ├── views/
│   │   │   ├── Login.vue      # 登录页
│   │   │   ├── Register.vue   # 注册页
│   │   │   └── Naming.vue     # 取名页（核心功能）
│   │   ├── App.vue            # 根组件
│   │   └── main.js            # 入口文件
│   ├── index.html             # HTML 模板
│   ├── vite.config.js         # Vite 配置
│   ├── package.json           # npm 配置
│   ├── .env.example           # 环境变量示例
│   └── .gitignore
│
├── .claude/skills/             # Claude Code Skills
│   ├── frontend-design.md     # 前端设计 Skill
│   └── LICENSE.txt            # Apache License 2.0
│
├── README.md                   # 项目说明文档
├── LICENSE                     # 开源许可证
└── .gitignore                  # Git 忽略配置
```

---

## 🎨 页面展示

### 登录页
- 毛玻璃效果卡片
- 渐变装饰圆圈动画
- 表单验证 & 加载状态

### 取名页
- 姓氏输入 & 性别选择
- 古风/现代/英文风格切换
- 特殊要求输入框
- 名字卡片 + 展开详情

### 名字详情展示
```
┌────────────────────────────────────────────┐
│  ①  张清源                    [>] 展开     │
│      清澈如水，源远流长                      │
├────────────────────────────────────────────┤
│  ┌──────────────┐  ┌──────────────┐       │
│  │ 💎 名字寓意   │  │ 📜 出处来源   │       │
│  │ 品性高洁...   │  │ 《诗经》...   │       │
│  └──────────────┘  └──────────────┘       │
│  ┌──────────────┐  ┌──────────────┐       │
│  │ ☯️ 五行属性   │  │ ⭐ 综合评分   │       │
│  │ 水水相扶     │  │ 96 分        │       │
│  └──────────────┘  └──────────────┘       │
└────────────────────────────────────────────┘
```

---

## 🔧 开发指南

### 添加新的取名风格

1. 后端 `main.py` 中的 `style_desc` 字典添加新风格
2. 前端 `Naming.vue` 中的 `styles` 数组添加对应选项

### 自定义前端 Skill

在 `Naming.vue` 中找到 Skill 接入点注释：

```javascript
// 此处接入用户自定义的前端优化Skill，把表单参数传给Skill预处理后再发给后端
```

### 数据库迁移

项目使用 SQLAlchemy ORM，修改 `models.py` 后重启服务自动建表。

---

## 📄 许可证

本项目采用 [Apache License 2.0](LICENSE) 许可证。

---

<div align="center">

**如果这个项目对你有帮助，请给一个 ⭐ Star 支持一下！**

Made with ❤️ by AI

</div>
