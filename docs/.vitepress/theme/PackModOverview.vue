<script setup>
import { computed, onMounted, ref } from 'vue'
import { withBase } from 'vitepress'

const entries = ref([])
const query = ref('')
const category = ref('')
const error = ref('')

onMounted(async () => {
  try {
    const response = await fetch(withBase('/data/mod-catalogue.json'))
    if (!response.ok) throw new Error(String(response.status))
    entries.value = await response.json()
  } catch {
    error.value = '模组概览暂时无法加载，请查看下方的模组分类目录。'
  }
})

const counts = computed(() => {
  const totals = new Map()
  for (const entry of entries.value) totals.set(entry.category, (totals.get(entry.category) || 0) + 1)
  return [...totals].map(([name, count]) => ({ name, count })).sort((a, b) => b.count - a.count || a.name.localeCompare(b.name, 'zh-CN'))
})
const maximum = computed(() => Math.max(1, ...counts.value.map(item => item.count)))
const rows = computed(() => {
  const term = query.value.trim().toLocaleLowerCase()
  return entries.value.filter(entry =>
    (!category.value || entry.category === category.value) &&
    (!term || `${entry.title} ${entry.name} ${entry.id} ${entry.category}`.toLocaleLowerCase().includes(term)))
})
</script>

<template>
  <section class="pack-mod-overview" aria-labelledby="pack-mod-overview-title">
    <div class="overview-heading">
      <div>
        <h2 id="pack-mod-overview-title">整合包模组分布</h2>
        <p>按玩法分类浏览当前快照中的模组，并可直接进入模组条目。</p>
      </div>
      <label class="search-label">
        搜索模组
        <input v-model="query" type="search" placeholder="名称、分类或模组 ID" />
      </label>
    </div>

    <p v-if="error" class="load-error" role="alert">{{ error }}</p>
    <template v-else>
      <div class="overview-summary" aria-live="polite">
        <div><strong>{{ entries.length }}</strong><span>已收录模组</span></div>
        <div><strong>{{ counts.length }}</strong><span>玩法分类</span></div>
        <div><strong>{{ rows.length }}</strong><span>当前匹配</span></div>
      </div>

      <div class="category-chart" aria-label="按分类统计模组数量">
        <button
          v-for="item in counts"
          :key="item.name"
          class="category-row"
          type="button"
          :aria-pressed="category === item.name"
          @click="category = category === item.name ? '' : item.name"
        >
          <span class="category-name">{{ item.name }}</span>
          <span class="bar-track" aria-hidden="true"><span class="bar-fill" :style="{ width: `${item.count / maximum * 100}%` }"></span></span>
          <span class="bar-count">{{ item.count }}</span>
        </button>
      </div>

      <div class="results-heading">
        <h3>{{ category || '全部模组' }}</h3>
        <button v-if="category || query" class="clear-filter" type="button" @click="category = ''; query = ''">清除筛选</button>
      </div>
      <ul v-if="rows.length" class="mod-results">
        <li v-for="entry in rows" :key="entry.slug">
          <a :href="withBase(`/mods/entries/${entry.slug}.html`)">{{ entry.title }}</a>
          <span>{{ entry.name }} · <code>{{ entry.id }}</code> · {{ entry.version }}</span>
        </li>
      </ul>
      <p v-else class="empty-results">没有匹配的模组。</p>
      <p class="overview-note">统计来自整合包模组清单。单人专用的 Buildwright Server 按项目说明排除。</p>
    </template>
  </section>
</template>

<style scoped>
.pack-mod-overview { margin: 30px 0; padding: 22px; border: 1px solid var(--vp-c-divider); border-radius: 14px; background: var(--vp-c-bg-soft); }
.overview-heading { display: flex; flex-wrap: wrap; align-items: end; justify-content: space-between; gap: 14px; }
.overview-heading h2 { margin: 0; border: 0; padding: 0; font-size: 1.35rem; }
.overview-heading p, .overview-note { margin: 6px 0 0; color: var(--vp-c-text-2); font-size: .88rem; }
.search-label { display: grid; gap: 5px; min-width: min(100%, 250px); color: var(--vp-c-text-2); font-size: .82rem; }
.search-label input { width: 100%; padding: 8px 10px; border: 1px solid var(--vp-c-divider); border-radius: 7px; background: var(--vp-c-bg); color: var(--vp-c-text-1); }
.overview-summary { display: flex; flex-wrap: wrap; gap: 24px; margin: 18px 0; }
.overview-summary div { display: grid; gap: 2px; }
.overview-summary strong { font-size: 1.35rem; font-variant-numeric: tabular-nums; }
.overview-summary span { color: var(--vp-c-text-2); font-size: .78rem; }
.category-chart { display: grid; gap: 5px; }
.category-row { display: grid; grid-template-columns: minmax(140px, 225px) minmax(60px, 1fr) 34px; align-items: center; gap: 12px; width: 100%; padding: 6px 5px; border: 0; border-radius: 6px; background: transparent; color: var(--vp-c-text-1); text-align: left; cursor: pointer; }
.category-row:hover, .category-row[aria-pressed='true'] { background: var(--vp-c-bg); }
.category-row[aria-pressed='true'] .category-name { color: var(--vp-c-brand-1); font-weight: 650; }
.bar-track { height: 11px; overflow: hidden; border-radius: 999px; background: var(--vp-c-divider); }
.bar-fill { display: block; height: 100%; border-radius: inherit; background: var(--vp-c-brand-1); transition: width .18s ease; }
.bar-count { color: var(--vp-c-text-2); text-align: right; font-variant-numeric: tabular-nums; }
.results-heading { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; margin-top: 20px; border-top: 1px solid var(--vp-c-divider); padding-top: 14px; }
.results-heading h3 { margin: 0; font-size: 1rem; }
.clear-filter { border: 0; background: transparent; color: var(--vp-c-brand-1); cursor: pointer; }
.mod-results { display: grid; grid-template-columns: repeat(auto-fit, minmax(min(100%, 235px), 1fr)); gap: 8px; margin: 10px 0 0; padding: 0; list-style: none; }
.mod-results li { min-width: 0; padding: 10px 12px; border: 1px solid var(--vp-c-divider); border-radius: 9px; background: var(--vp-c-bg); }
.mod-results a { font-weight: 600; }
.mod-results span { display: block; margin-top: 4px; color: var(--vp-c-text-2); font-size: .76rem; overflow-wrap: anywhere; }
.empty-results, .load-error { color: var(--vp-c-text-2); }
.overview-note { margin-top: 14px; font-size: .76rem; }
@media (max-width: 520px) { .pack-mod-overview { padding: 15px; } .category-row { grid-template-columns: 1fr 42px; gap: 3px 9px; } .bar-track { grid-column: 1; grid-row: 2; } .bar-count { grid-column: 2; grid-row: 1 / span 2; } }
</style>
