<template>
  <div class="naming-page">
    <!-- 装饰背景 -->
    <div class="bg-decoration">
      <div class="circle circle-1"></div>
      <div class="circle circle-2"></div>
      <div class="circle circle-3"></div>
    </div>

    <!-- 主容器 -->
    <div class="container">
      <!-- 头部 -->
      <header class="header">
        <div class="header-left">
          <div class="logo">
            <span class="logo-icon">AI</span>
          </div>
          <div>
            <h1>智能取名</h1>
            <p>AI 帮你起个好名字 ✨</p>
          </div>
        </div>
        <button class="logout-btn" @click="handleLogout">
          退出 →
        </button>
      </header>

      <!-- 表单卡片 -->
      <div class="form-card">
        <div class="card-top-bar"></div>

        <div class="field">
          <label class="label">
            <span class="label-icon">姓</span>
            姓氏
          </label>
          <div class="input-wrapper">
            <input v-model="form.surname" type="text" placeholder="输入你的姓氏" required />
          </div>
        </div>

        <div class="field">
          <label class="label">
            <span class="label-icon">性</span>
            性别
          </label>
          <div class="gender-group">
            <button :class="['gender-btn', { active: form.gender === '男' }]" @click="form.gender = '男'">
              <span class="gender-emoji">👦</span>
              <span>男</span>
            </button>
            <button :class="['gender-btn', { active: form.gender === '女' }]" @click="form.gender = '女'">
              <span class="gender-emoji">👧</span>
              <span>女</span>
            </button>
          </div>
        </div>

        <div class="field">
          <label class="label">
            <span class="label-icon">风</span>
            风格
          </label>
          <div class="style-group">
            <button
              v-for="style in styles"
              :key="style.value"
              :class="['style-btn', { active: form.style === style.value }]"
              @click="form.style = style.value"
            >
              <span class="style-emoji">{{ style.icon }}</span>
              <span>{{ style.label }}</span>
            </button>
          </div>
        </div>

        <div class="field">
          <label class="label">
            <span class="label-icon">求</span>
            特殊要求
            <span class="label-hint">（选填）</span>
          </label>
          <div class="input-wrapper">
            <textarea
              v-model="form.extra_info"
              placeholder="比如：希望包含某个字、五行属性、寓意偏好等..."
              rows="3"
            ></textarea>
          </div>
        </div>

        <!-- 此处接入用户自定义的前端优化Skill，把表单参数传给Skill预处理后再发给后端 -->

        <button class="generate-btn" @click="handleGenerate" :disabled="loading || !form.surname">
          <span v-if="loading" class="spinner"></span>
          <span v-else class="btn-icon">✨</span>
          <span>{{ loading ? 'AI 正在生成...' : '生成名字' }}</span>
        </button>
      </div>

      <!-- 结果区域 -->
      <Transition name="fade">
        <div v-if="names.length > 0" class="result-card">
          <div class="card-top-bar"></div>
          <div class="result-header">
            <h2>
              <span class="result-icon">🎯</span>
              为你推荐
            </h2>
            <button class="refresh-btn" @click="handleRefresh" :disabled="refreshing">
              <span :class="['refresh-icon', { spinning: refreshing }]">↻</span>
              {{ refreshing ? '刷新中' : '换一批' }}
            </button>
          </div>

          <div class="names-list">
            <div
              v-for="(item, index) in names"
              :key="index"
              :class="['name-card', { expanded: expandedIndex === index }]"
              :style="{ animationDelay: `${index * 0.1}s` }"
            >
              <div class="name-card-main" @click="toggleExpand(index)">
                <div class="name-badge">{{ index + 1 }}</div>
                <div class="name-content">
                  <div class="name-text">{{ item.name }}</div>
                  <div class="name-analysis">{{ item.analysis }}</div>
                </div>
                <div :class="['name-arrow', { rotated: expandedIndex === index }]">
                  <svg width="20" height="20" viewBox="0 0 20 20" fill="none">
                    <path d="M7 4L13 10L7 16" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/>
                  </svg>
                </div>
              </div>

              <!-- 展开详情 -->
              <Transition name="expand">
                <div v-if="expandedIndex === index && item.details" class="name-details">
                  <div class="details-grid">
                    <div class="detail-item">
                      <div class="detail-icon">💎</div>
                      <div class="detail-content">
                        <div class="detail-label">名字寓意</div>
                        <div class="detail-value">{{ item.details.meaning }}</div>
                      </div>
                    </div>
                    <div class="detail-item">
                      <div class="detail-icon">📜</div>
                      <div class="detail-content">
                        <div class="detail-label">出处来源</div>
                        <div class="detail-value">{{ item.details.origin }}</div>
                      </div>
                    </div>
                    <div class="detail-item">
                      <div class="detail-icon">☯️</div>
                      <div class="detail-content">
                        <div class="detail-label">五行属性</div>
                        <div class="detail-value">{{ item.details.wuxing }}</div>
                      </div>
                    </div>
                    <div class="detail-item">
                      <div class="detail-icon">⭐</div>
                      <div class="detail-content">
                        <div class="detail-label">综合评分</div>
                        <div class="detail-value score">{{ item.details.score }}分</div>
                      </div>
                    </div>
                  </div>
                </div>
              </Transition>
            </div>
          </div>
        </div>
      </Transition>

      <!-- 错误提示 -->
      <Transition name="fade">
        <div v-if="error" class="error-toast">
          <span>⚠️</span>
          {{ error }}
        </div>
      </Transition>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import request from '../services/request'

const router = useRouter()
const loading = ref(false)
const refreshing = ref(false)
const error = ref('')
const names = ref([])
const expandedIndex = ref(-1)

const styles = [
  { label: '古风', value: '古风', icon: '🏮' },
  { label: '现代', value: '现代', icon: '💫' },
  { label: '英文', value: '英文', icon: '🌍' },
]

const form = reactive({
  surname: '',
  gender: '男',
  style: '古风',
  extra_info: '',
})

const toggleExpand = (index) => {
  expandedIndex.value = expandedIndex.value === index ? -1 : index
}

const handleGenerate = async () => {
  if (!form.surname) return

  loading.value = true
  error.value = ''
  names.value = []
  expandedIndex.value = -1

  try {
    const res = await request.post('/api/generate-name', {
      surname: form.surname,
      gender: form.gender,
      style: form.style,
      extra_info: form.extra_info || null,
    })
    names.value = res.data.names
  } catch (err) {
    error.value = err.response?.status === 401
      ? '登录已过期，请重新登录'
      : (err.response?.data?.detail || '生成失败，请重试')
  } finally {
    loading.value = false
  }
}

const handleRefresh = async () => {
  if (!form.surname) return

  refreshing.value = true
  error.value = ''
  expandedIndex.value = -1

  try {
    const res = await request.post('/api/refresh-names', {
      surname: form.surname,
      gender: form.gender,
      style: form.style,
      extra_info: form.extra_info || null,
    })
    names.value = res.data.names
  } catch (err) {
    error.value = '刷新失败，请重试'
  } finally {
    refreshing.value = false
  }
}

const handleLogout = () => {
  localStorage.removeItem('token')
  router.push('/login')
}
</script>

<style scoped>
.naming-page {
  min-height: 100vh;
  padding: 20px;
  position: relative;
}

/* 装饰背景 */
.bg-decoration {
  position: fixed;
  inset: 0;
  pointer-events: none;
  overflow: hidden;
}

.circle {
  position: absolute;
  border-radius: 50%;
  opacity: 0.25;
}

.circle-1 {
  width: 500px;
  height: 500px;
  background: var(--primary-light);
  top: -150px;
  right: -100px;
  animation: float 18s ease-in-out infinite;
}

.circle-2 {
  width: 350px;
  height: 350px;
  background: var(--accent);
  bottom: -100px;
  left: -80px;
  animation: float 20s ease-in-out infinite reverse;
}

.circle-3 {
  width: 250px;
  height: 250px;
  background: var(--yellow);
  top: 50%;
  left: 50%;
  animation: float 15s ease-in-out infinite;
  animation-delay: -8s;
}

@keyframes float {
  0%, 100% { transform: translate(0, 0); }
  50% { transform: translate(30px, -30px); }
}

/* 容器 */
.container {
  max-width: 540px;
  margin: 0 auto;
  position: relative;
  z-index: 1;
}

/* 头部 */
.header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
  padding: 0 4px;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 14px;
}

.logo {
  width: 48px;
  height: 48px;
  background: var(--gradient-primary);
  border-radius: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 16px rgba(99, 102, 241, 0.3);
}

.logo-icon {
  font-size: 16px;
  font-weight: 900;
  color: white;
}

.header h1 {
  font-size: 22px;
  font-weight: 700;
  color: var(--text);
}

.header p {
  font-size: 13px;
  color: var(--text-secondary);
  margin-top: 2px;
}

.logout-btn {
  padding: 10px 20px;
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: 12px;
  color: var(--text-secondary);
  font-size: 14px;
  font-family: inherit;
  cursor: pointer;
  transition: all 0.3s;
}

.logout-btn:hover {
  background: var(--surface-hover);
  color: var(--text);
  border-color: var(--primary);
}

/* 表单卡片 */
.form-card {
  background: var(--surface);
  backdrop-filter: blur(20px);
  border: 1px solid var(--border);
  border-radius: 20px;
  padding: 28px 24px;
  margin-bottom: 20px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.06);
  position: relative;
  overflow: hidden;
}

.card-top-bar {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: var(--gradient-primary);
}

.field {
  margin-bottom: 22px;
}

.label {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 10px;
  font-size: 14px;
  font-weight: 500;
  color: var(--text);
}

.label-icon {
  width: 24px;
  height: 24px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--gradient-primary);
  border-radius: 6px;
  font-size: 12px;
  color: white;
}

.label-hint {
  color: var(--text-muted);
  font-size: 12px;
  font-weight: 400;
}

/* 输入框 */
.input-wrapper input,
.input-wrapper textarea {
  width: 100%;
  padding: 14px 16px;
  background: var(--surface-solid);
  border: 2px solid var(--border);
  border-radius: 14px;
  color: var(--text);
  font-size: 15px;
  font-family: inherit;
  transition: all 0.3s;
  resize: none;
}

.input-wrapper input:focus,
.input-wrapper textarea:focus {
  outline: none;
  border-color: var(--primary);
  box-shadow: 0 0 0 4px rgba(99, 102, 241, 0.1);
}

.input-wrapper input::placeholder,
.input-wrapper textarea::placeholder {
  color: var(--text-muted);
}

/* 性别选择 */
.gender-group {
  display: flex;
  gap: 12px;
}

.gender-btn {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  padding: 14px;
  background: var(--surface-solid);
  border: 2px solid var(--border);
  border-radius: 14px;
  color: var(--text-secondary);
  font-size: 15px;
  font-family: inherit;
  cursor: pointer;
  transition: all 0.3s;
}

.gender-btn:hover {
  border-color: var(--primary);
  background: rgba(99, 102, 241, 0.05);
}

.gender-btn.active {
  background: var(--gradient-primary);
  border-color: transparent;
  color: white;
  box-shadow: 0 4px 16px rgba(99, 102, 241, 0.3);
}

.gender-emoji {
  font-size: 20px;
}

/* 风格选择 */
.style-group {
  display: flex;
  gap: 10px;
}

.style-btn {
  flex: 1;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  padding: 16px 12px;
  background: var(--surface-solid);
  border: 2px solid var(--border);
  border-radius: 14px;
  color: var(--text-secondary);
  font-size: 13px;
  font-family: inherit;
  cursor: pointer;
  transition: all 0.3s;
}

.style-btn:hover {
  border-color: var(--primary);
  transform: translateY(-2px);
}

.style-btn.active {
  background: rgba(99, 102, 241, 0.1);
  border-color: var(--primary);
  color: var(--primary);
}

.style-emoji {
  font-size: 24px;
}

/* 生成按钮 */
.generate-btn {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  padding: 16px;
  background: var(--gradient-primary);
  color: white;
  border: none;
  border-radius: 14px;
  font-size: 16px;
  font-weight: 600;
  font-family: inherit;
  cursor: pointer;
  transition: all 0.3s;
  margin-top: 4px;
  box-shadow: 0 4px 16px rgba(99, 102, 241, 0.3);
}

.generate-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(99, 102, 241, 0.4);
}

.generate-btn:active:not(:disabled) {
  transform: translateY(0);
}

.generate-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.btn-icon {
  font-size: 20px;
}

.spinner {
  width: 20px;
  height: 20px;
  border: 3px solid rgba(255,255,255,0.3);
  border-top-color: white;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

/* 结果卡片 */
.result-card {
  background: var(--surface);
  backdrop-filter: blur(20px);
  border: 1px solid var(--border);
  border-radius: 20px;
  padding: 24px;
  box-shadow: 0 10px 40px rgba(0, 0, 0, 0.06);
  position: relative;
  overflow: hidden;
}

.result-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 20px;
}

.result-header h2 {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 18px;
  font-weight: 600;
  color: var(--text);
}

.result-icon {
  font-size: 20px;
}

.refresh-btn {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 10px 18px;
  background: var(--surface-solid);
  border: 1px solid var(--border);
  border-radius: 12px;
  color: var(--text-secondary);
  font-size: 14px;
  font-family: inherit;
  cursor: pointer;
  transition: all 0.3s;
}

.refresh-btn:hover:not(:disabled) {
  background: rgba(99, 102, 241, 0.1);
  border-color: var(--primary);
  color: var(--primary);
}

.refresh-btn:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.refresh-icon {
  font-size: 16px;
  display: inline-block;
}

.refresh-icon.spinning {
  animation: spin 1s linear infinite;
}

/* 名字列表 */
.names-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.name-card {
  background: var(--surface-solid);
  border: 1px solid var(--border);
  border-radius: 14px;
  overflow: hidden;
  animation: slideUp 0.4s ease forwards;
  opacity: 0;
  transition: all 0.3s;
}

.name-card:hover {
  border-color: var(--primary-light);
}

.name-card.expanded {
  border-color: var(--primary);
  box-shadow: 0 4px 20px rgba(99, 102, 241, 0.15);
}

@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(12px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

.name-card-main {
  display: flex;
  align-items: center;
  gap: 16px;
  padding: 18px 20px;
  cursor: pointer;
  transition: background 0.3s;
}

.name-card-main:hover {
  background: rgba(99, 102, 241, 0.03);
}

.name-badge {
  width: 36px;
  height: 36px;
  display: flex;
  align-items: center;
  justify-content: center;
  background: var(--gradient-primary);
  border-radius: 10px;
  font-size: 16px;
  font-weight: 700;
  color: white;
  flex-shrink: 0;
}

.name-content {
  flex: 1;
}

.name-text {
  font-size: 20px;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 4px;
  letter-spacing: 2px;
}

.name-analysis {
  font-size: 13px;
  color: var(--text-secondary);
  line-height: 1.5;
}

.name-arrow {
  color: var(--text-muted);
  transition: all 0.3s;
  flex-shrink: 0;
}

.name-arrow.rotated {
  transform: rotate(90deg);
  color: var(--primary);
}

/* 展开详情 */
.name-details {
  padding: 0 20px 20px;
  border-top: 1px solid var(--border);
  margin-top: 0;
}

.details-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  padding-top: 16px;
}

.detail-item {
  display: flex;
  gap: 12px;
  padding: 12px;
  background: rgba(99, 102, 241, 0.04);
  border-radius: 12px;
}

.detail-icon {
  font-size: 24px;
  flex-shrink: 0;
}

.detail-content {
  flex: 1;
  min-width: 0;
}

.detail-label {
  font-size: 11px;
  color: var(--text-muted);
  margin-bottom: 4px;
  text-transform: uppercase;
  letter-spacing: 1px;
}

.detail-value {
  font-size: 13px;
  color: var(--text);
  line-height: 1.5;
}

.detail-value.score {
  font-size: 18px;
  font-weight: 700;
  color: var(--primary);
}

/* 展开动画 */
.expand-enter-active {
  animation: expandIn 0.3s ease;
}

.expand-leave-active {
  animation: expandIn 0.3s ease reverse;
}

@keyframes expandIn {
  from {
    opacity: 0;
    max-height: 0;
  }
  to {
    opacity: 1;
    max-height: 300px;
  }
}

/* 错误提示 */
.error-toast {
  position: fixed;
  bottom: 24px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  align-items: center;
  gap: 10px;
  padding: 14px 24px;
  background: #fef2f2;
  border: 1px solid #fecaca;
  border-radius: 12px;
  color: var(--error);
  font-size: 14px;
  z-index: 100;
  box-shadow: 0 8px 32px rgba(248, 113, 113, 0.2);
}

/* 动画 */
.fade-enter-active {
  transition: all 0.5s ease;
}

.fade-leave-active {
  transition: all 0.3s ease;
}

.fade-enter-from {
  opacity: 0;
  transform: translateY(20px);
}

.fade-leave-to {
  opacity: 0;
}

/* 响应式 */
@media (max-width: 480px) {
  .container {
    padding: 0 4px;
  }

  .header h1 {
    font-size: 20px;
  }

  .style-group {
    flex-wrap: wrap;
  }

  .style-btn {
    min-width: calc(33.33% - 8px);
  }

  .name-text {
    font-size: 18px;
  }

  .details-grid {
    grid-template-columns: 1fr;
  }
}
</style>
