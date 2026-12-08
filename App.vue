<script setup>
import { computed, onMounted, onUnmounted, ref, watch } from 'vue'
import { ArrowUpRight, Bell, ChevronDown, LogIn, LogOut, Menu, X } from 'lucide-vue-next'
import gsap from 'gsap'
import HomePage from './HomePage.vue'
import LoginPage from './LoginPage.vue'
import ContentPage from './ContentPage.vue'
import { routeHref } from './catalog.js'
import { studentAccount } from './demoAccounts.js'
import { clearAdminSession, getAdminHandoffUrl, readAdminSession, saveAdminSession } from './demoAdmin.js'
import { platformBrandLines, platformName } from './platform.js'

const authStorageKey = 'ptl-demo-auth'
const savedAccount = localStorage.getItem(authStorageKey)
const path = ref(parseHash())
const isMenuOpen = ref(false)
const savedAdminSession = readAdminSession()
const savedStudent = savedAccount === 'true' || savedAccount === studentAccount.id
const currentAccount = ref(savedAdminSession?.account ?? (savedStudent ? studentAccount : null))
const sessionNotice = ref('')
const managementError = ref('')
const openingManagement = ref(false)
const isLoggedIn = computed(() => currentAccount.value !== null)
const showAccountMenu = ref(false)
const accountControl = ref(null)
const accountTrigger = ref(null)

function parseHash() {
  const raw = window.location.hash.replace(/^#\/?/, '')
  if (!raw) return []
  const segments = raw.split('/').filter(Boolean).map((segment) => decodeURIComponent(segment))
  if (segments[0] === '行业标准') {
    window.history.replaceState(window.history.state, '', routeHref())
    return []
  }
  return segments
}

function updateRoute() {
  path.value = parseHash()
  isMenuOpen.value = false
  showAccountMenu.value = false
  window.scrollTo({ top: 0, behavior: 'instant' })
}

function goLogin() {
  window.location.hash = '/登录'
}

function login(account, token) {
  clearAdminSession()
  localStorage.removeItem(authStorageKey)
  if (token) saveAdminSession(account, token)
  else localStorage.setItem(authStorageKey, account.id)
  currentAccount.value = account
  sessionNotice.value = ''
  managementError.value = ''
  window.location.hash = '/'
}

function logout(notice = '') {
  clearAdminSession()
  currentAccount.value = null
  localStorage.removeItem(authStorageKey)
  showAccountMenu.value = false
  sessionNotice.value = notice
  window.location.hash = '/登录'
}

async function openManagement() {
  if (openingManagement.value) return
  const session = readAdminSession()
  if (!session) {
    logout('演示会话已失效，请重新登录。')
    return
  }
  openingManagement.value = true
  managementError.value = ''
  try {
    const url = await getAdminHandoffUrl(session.token)
    if (readAdminSession()?.token === session.token) window.location.assign(url)
  } catch (failure) {
    if (readAdminSession()?.token !== session.token) return
    if (failure.code === 403) logout('演示会话已失效，请重新登录。')
    else managementError.value = failure.message
  } finally {
    openingManagement.value = false
  }
}

function handlePointerDown(event) {
  if (showAccountMenu.value && !accountControl.value?.contains(event.target)) {
    showAccountMenu.value = false
  }
}

function closeAccountMenu() {
  showAccountMenu.value = false
  accountTrigger.value?.focus()
}

const activeNav = computed(() => path.value[0] || '首页')
const isLoginRoute = computed(() => path.value[0] === '登录')

const navItems = [
  { label: '首页', href: routeHref() },
  { label: '课程学习', href: routeHref('课程学习') },
  { label: '课程成绩', href: routeHref('课程成绩') },
  { label: '公告', href: routeHref('公告') },
]

onMounted(() => {
  window.addEventListener('hashchange', updateRoute)
  document.addEventListener('pointerdown', handlePointerDown)
})

onUnmounted(() => {
  window.removeEventListener('hashchange', updateRoute)
  document.removeEventListener('pointerdown', handlePointerDown)
})

watch(path, () => {
  if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return
  window.setTimeout(() => {
    gsap.fromTo('.page-enter', { y: 18, opacity: 0 }, { y: 0, opacity: 1, duration: 0.65, ease: 'power3.out', clearProps: 'transform' })
  }, 0)
})
</script>

<template>
  <div class="app-shell">
    <div v-if="!isLoginRoute" class="topline">
      <div class="container topline__inner">
        <span><span class="status-dot"></span>云渲染演示环境 · 资料与成绩实时保存</span>
        <span class="topline__meta">当前单位：普瑞赛思<span v-if="currentAccount"> · {{ currentAccount.role }}</span></span>
      </div>
    </div>

    <header v-if="!isLoginRoute" class="site-header">
      <div class="container header-inner">
        <a class="brand" :href="routeHref()" aria-label="返回首页">
          <img src="/assets/ptl-logo.webp" alt="普瑞赛思" />
          <span class="brand-divider"></span>
          <span class="brand-title">
            <span v-for="line in platformBrandLines" :key="line">{{ line }}</span>
          </span>
        </a>

        <nav class="desktop-nav" aria-label="主导航">
          <a v-for="item in navItems" :key="item.label" :href="item.href" :class="{ active: activeNav === item.label }">
            <span>{{ item.label }}</span>
          </a>
        </nav>

        <div class="header-actions">
          <a class="icon-button notification-button" :href="routeHref('公告')" aria-label="查看公告">
            <Bell :size="18" stroke-width="1.8" />
            <i></i>
          </a>
          <div v-if="currentAccount" ref="accountControl" class="account-control" @keydown.esc="showAccountMenu && closeAccountMenu()">
            <button
              ref="accountTrigger"
              class="account-trigger"
              type="button"
              :aria-label="`${currentAccount.name}，${currentAccount.role}，账号菜单`"
              :aria-expanded="showAccountMenu"
              aria-controls="account-popover"
              @click="showAccountMenu = !showAccountMenu"
            >
              <span class="avatar" aria-hidden="true">{{ currentAccount.name[0] }}</span>
              <span class="account-copy"><b>{{ currentAccount.name }}</b><small>{{ currentAccount.role }}</small></span>
              <ChevronDown :size="15" aria-hidden="true" />
            </button>
            <div v-show="showAccountMenu" id="account-popover" class="account-popover">
              <p>当前身份</p>
              <strong>{{ currentAccount.name }} · {{ currentAccount.role }}</strong>
              <button v-if="currentAccount.hasManagementEntry" class="account-management" type="button" :disabled="openingManagement" @click="openManagement">
                {{ openingManagement ? '正在打开管理后台…' : '管理后台' }} <ArrowUpRight :size="14" aria-hidden="true" />
              </button>
              <p v-if="managementError" class="account-error" role="alert">{{ managementError }}</p>
              <button class="account-logout" type="button" @click="logout()"><LogOut :size="14" aria-hidden="true" />退出演示账号</button>
            </div>
          </div>
          <a v-else class="account-login" :href="routeHref('登录')"><LogIn :size="16" aria-hidden="true" />登录</a>
          <button class="mobile-menu-button" type="button" aria-label="打开菜单" @click="isMenuOpen = !isMenuOpen">
            <X v-if="isMenuOpen" :size="21" />
            <Menu v-else :size="21" />
          </button>
        </div>
      </div>
      <div v-if="isMenuOpen" class="mobile-nav">
        <a v-for="item in navItems" :key="item.label" :href="item.href">{{ item.label }}</a>
      </div>
    </header>

    <div class="page-enter">
      <LoginPage v-if="isLoginRoute" :session-notice="sessionNotice" @login="login" />
      <HomePage v-else-if="path.length === 0" :is-logged-in="isLoggedIn" @login="goLogin" />
      <ContentPage v-else :path="path" :is-logged-in="isLoggedIn" @login="goLogin" />
    </div>

    <footer v-if="!isLoginRoute" class="site-footer">
      <div class="container footer-grid">
        <div>
          <div class="footer-brand"><img src="/assets/ptl-logo.webp" alt="普瑞赛思" /><span>{{ platformName }}</span></div>
          <p>面向新能源电池产业的岗位能力学习与验证平台。</p>
        </div>
        <div class="footer-links">
          <a :href="routeHref('课程学习')">课程学习</a>
          <a :href="routeHref('课程成绩')">课程成绩</a>
          <a :href="routeHref('公告')">公告</a>
        </div>
        <div class="footer-right">© 2026 PTL Precision Testing Laboratory<br />云渲染模拟数据 · 仅用于产品演示</div>
      </div>
    </footer>
  </div>
</template>
