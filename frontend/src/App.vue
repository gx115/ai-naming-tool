<template>
  <router-view />
</template>

<script setup>
</script>

<style>
@import url('https://fonts.googleapis.com/css2?family=Noto+Sans+SC:wght@300;400;500;700;900&display=swap');

:root {
  /* 阳光配色 */
  --primary: #6366f1;
  --primary-light: #818cf8;
  --accent: #f472b6;
  --accent-light: #f9a8d4;
  --orange: #fb923c;
  --yellow: #fbbf24;
  --success: #34d399;
  --error: #f87171;

  /* 明亮中性色 */
  --bg: #f8fafc;
  --bg-gradient: linear-gradient(135deg, #fef9c3 0%, #fce7f3 50%, #e0e7ff 100%);
  --surface: rgba(255, 255, 255, 0.8);
  --surface-solid: #ffffff;
  --surface-hover: rgba(255, 255, 255, 0.95);
  --text: #1e293b;
  --text-secondary: #64748b;
  --text-muted: #94a3b8;
  --border: rgba(0, 0, 0, 0.08);
  --border-hover: rgba(0, 0, 0, 0.15);

  /* 渐变 */
  --gradient-primary: linear-gradient(135deg, #6366f1, #a855f7, #ec4899);
  --gradient-warm: linear-gradient(135deg, #fb923c, #f472b6, #a855f7);
  --gradient-sunny: linear-gradient(135deg, #fbbf24, #fb923c, #f472b6);
  --gradient-sky: linear-gradient(135deg, #38bdf8, #6366f1, #a855f7);
}

* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: 'Noto Sans SC', -apple-system, BlinkMacSystemFont, sans-serif;
  background: var(--bg);
  background-image: var(--bg-gradient);
  min-height: 100vh;
  color: var(--text);
  overflow-x: hidden;
  -webkit-font-smoothing: antialiased;
}

::selection {
  background: var(--primary);
  color: white;
}

::-webkit-scrollbar {
  width: 6px;
}

::-webkit-scrollbar-track {
  background: transparent;
}

::-webkit-scrollbar-thumb {
  background: var(--primary-light);
  border-radius: 3px;
}
</style>
