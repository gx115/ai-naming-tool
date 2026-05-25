<template>
  <div class="register-page">
    <!-- 装饰背景 -->
    <div class="bg-decoration">
      <div class="circle circle-1"></div>
      <div class="circle circle-2"></div>
      <div class="circle circle-3"></div>
    </div>

    <div class="register-card">
      <div class="card-top-bar"></div>

      <!-- Logo -->
      <div class="logo">
        <span class="logo-text">✨</span>
      </div>

      <h1 class="title">创建账号</h1>
      <p class="subtitle">加入我们，开启智能取名之旅</p>

      <form @submit.prevent="handleRegister" class="form">
        <div class="input-group">
          <div class="input-wrapper">
            <span class="input-icon">👤</span>
            <input
              v-model="form.username"
              type="text"
              placeholder="用户名（3-20字符）"
              required
            />
          </div>
          <Transition name="slide">
            <span v-if="errors.username" class="field-error">{{ errors.username }}</span>
          </Transition>
        </div>

        <div class="input-group">
          <div class="input-wrapper">
            <span class="input-icon">🔒</span>
            <input
              v-model="form.password"
              type="password"
              placeholder="密码（至少6位）"
              required
            />
          </div>
          <Transition name="slide">
            <span v-if="errors.password" class="field-error">{{ errors.password }}</span>
          </Transition>
        </div>

        <div class="input-group">
          <div class="input-wrapper">
            <span class="input-icon">🔐</span>
            <input
              v-model="form.confirmPassword"
              type="password"
              placeholder="确认密码"
              required
            />
          </div>
          <Transition name="slide">
            <span v-if="errors.confirmPassword" class="field-error">{{ errors.confirmPassword }}</span>
          </Transition>
        </div>

        <Transition name="slide">
          <div v-if="error" class="error-msg">
            <span>⚠️</span> {{ error }}
          </div>
        </Transition>

        <Transition name="slide">
          <div v-if="success" class="success-msg">
            <span>✅</span> {{ success }}
          </div>
        </Transition>

        <button type="submit" :disabled="loading" class="submit-btn">
          <span v-if="loading" class="spinner"></span>
          <span>{{ loading ? '注册中...' : '立即注册' }}</span>
          <span v-if="!loading" class="btn-arrow">→</span>
        </button>
      </form>

      <div class="footer">
        <router-link to="/login" class="login-link">
          已有账号？<span>立即登录</span>
        </router-link>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import { useRouter } from 'vue-router'
import request from '../services/request'

const router = useRouter()
const loading = ref(false)
const error = ref('')
const success = ref('')

const form = reactive({
  username: '',
  password: '',
  confirmPassword: '',
})

const errors = reactive({
  username: '',
  password: '',
  confirmPassword: '',
})

const validate = () => {
  let valid = true
  errors.username = ''
  errors.password = ''
  errors.confirmPassword = ''

  if (form.username.length < 3 || form.username.length > 20) {
    errors.username = '用户名需要3-20个字符'
    valid = false
  }

  if (form.password.length < 6) {
    errors.password = '密码至少需要6个字符'
    valid = false
  }

  if (form.password !== form.confirmPassword) {
    errors.confirmPassword = '两次密码输入不一致'
    valid = false
  }

  return valid
}

const handleRegister = async () => {
  if (!validate()) return

  loading.value = true
  error.value = ''
  success.value = ''

  try {
    await request.post('/api/register', {
      username: form.username,
      password: form.password,
    })
    success.value = '注册成功！即将跳转...'
    setTimeout(() => router.push('/login'), 1500)
  } catch (err) {
    error.value = err.response?.data?.detail || '注册失败，请重试'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.register-page {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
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
  opacity: 0.3;
}

.circle-1 {
  width: 350px;
  height: 350px;
  background: var(--accent);
  top: -80px;
  left: -80px;
  animation: float 16s ease-in-out infinite;
}

.circle-2 {
  width: 280px;
  height: 280px;
  background: var(--primary-light);
  bottom: -60px;
  right: -60px;
  animation: float 18s ease-in-out infinite reverse;
}

.circle-3 {
  width: 200px;
  height: 200px;
  background: var(--yellow);
  top: 40%;
  right: 20%;
  animation: float 14s ease-in-out infinite;
  animation-delay: -7s;
}

@keyframes float {
  0%, 100% { transform: translate(0, 0) scale(1); }
  50% { transform: translate(25px, -25px) scale(1.05); }
}

/* 注册卡片 */
.register-card {
  width: 100%;
  max-width: 400px;
  background: var(--surface);
  backdrop-filter: blur(20px);
  border: 1px solid var(--border);
  border-radius: 24px;
  padding: 40px 32px;
  position: relative;
  z-index: 1;
  box-shadow: 0 20px 60px rgba(0, 0, 0, 0.08);
  overflow: hidden;
}

.card-top-bar {
  position: absolute;
  top: 0;
  left: 0;
  right: 0;
  height: 4px;
  background: var(--gradient-warm);
}

/* Logo */
.logo {
  width: 72px;
  height: 72px;
  margin: 0 auto 20px;
  background: var(--gradient-warm);
  border-radius: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 8px 24px rgba(244, 114, 182, 0.3);
}

.logo-text {
  font-size: 32px;
}

/* 标题 */
.title {
  text-align: center;
  font-size: 28px;
  font-weight: 700;
  color: var(--text);
  margin-bottom: 8px;
}

.subtitle {
  text-align: center;
  color: var(--text-secondary);
  font-size: 14px;
  margin-bottom: 32px;
}

/* 表单 */
.input-group {
  margin-bottom: 16px;
}

.input-wrapper {
  position: relative;
  display: flex;
  align-items: center;
}

.input-icon {
  position: absolute;
  left: 16px;
  font-size: 18px;
  z-index: 1;
}

.input-wrapper input {
  width: 100%;
  padding: 14px 16px 14px 48px;
  background: var(--surface-solid);
  border: 2px solid var(--border);
  border-radius: 14px;
  color: var(--text);
  font-size: 15px;
  font-family: inherit;
  transition: all 0.3s;
}

.input-wrapper input:focus {
  outline: none;
  border-color: var(--accent);
  box-shadow: 0 0 0 4px rgba(244, 114, 182, 0.1);
}

.input-wrapper input::placeholder {
  color: var(--text-muted);
}

.field-error {
  display: block;
  color: var(--error);
  font-size: 12px;
  margin-top: 6px;
  padding-left: 4px;
}

/* 消息 */
.error-msg,
.success-msg {
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 12px 16px;
  border-radius: 12px;
  font-size: 14px;
  margin-bottom: 16px;
}

.error-msg {
  background: #fef2f2;
  border: 1px solid #fecaca;
  color: var(--error);
}

.success-msg {
  background: #f0fdf4;
  border: 1px solid #bbf7d0;
  color: var(--success);
}

/* 按钮 */
.submit-btn {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 16px;
  background: var(--gradient-warm);
  color: white;
  border: none;
  border-radius: 14px;
  font-size: 16px;
  font-weight: 600;
  font-family: inherit;
  cursor: pointer;
  transition: all 0.3s;
  box-shadow: 0 4px 16px rgba(244, 114, 182, 0.3);
}

.submit-btn:hover:not(:disabled) {
  transform: translateY(-2px);
  box-shadow: 0 8px 24px rgba(244, 114, 182, 0.4);
}

.submit-btn:active:not(:disabled) {
  transform: translateY(0);
}

.submit-btn:disabled {
  opacity: 0.6;
  cursor: not-allowed;
}

.btn-arrow {
  font-size: 18px;
  transition: transform 0.3s;
}

.submit-btn:hover .btn-arrow {
  transform: translateX(4px);
}

.spinner {
  width: 18px;
  height: 18px;
  border: 2px solid rgba(255,255,255,0.3);
  border-top-color: white;
  border-radius: 50%;
  animation: spin 0.8s linear infinite;
}

@keyframes spin {
  to { transform: rotate(360deg); }
}

/* 底部 */
.footer {
  text-align: center;
  margin-top: 24px;
}

.login-link {
  color: var(--text-secondary);
  text-decoration: none;
  font-size: 14px;
  transition: color 0.3s;
}

.login-link:hover {
  color: var(--text);
}

.login-link span {
  color: var(--accent);
  font-weight: 600;
}

/* 动画 */
.slide-enter-active,
.slide-leave-active {
  transition: all 0.3s ease;
}

.slide-enter-from,
.slide-leave-to {
  opacity: 0;
  transform: translateY(-10px);
}

@media (max-width: 480px) {
  .register-card {
    padding: 32px 24px;
  }

  .title {
    font-size: 24px;
  }
}
</style>
