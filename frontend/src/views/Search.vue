<template>
  <div class="search-page">
    <SearchToolBar />
    <!-- 搜索结果列表 -->
    <div v-for="(info, index) in searchResultList" :key="index">
      <SearchResultItem :info="info" />
    </div>

    <!-- 无结果提示 -->
    <div v-if="searchResultList.length === 0" class="no-result">
      没有找到相关结果
    </div>
  </div>
</template>

<script setup>
import { ref, computed, watch, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import SearchToolBar from '@/components/SearchToolBar.vue'
import SearchResultItem from '@/components/SearchResultItem.vue'
import config from '@/config'
// import DB from '@/data/search.json'

const route = useRoute()
const searchResultList = ref([])

// 从路由中获取搜索关键词
const search = computed(() => {
  return route.params.searchText || ''
})

// 搜索方法
async function doSearchResult(keyword) {
  const query = keyword.trim()

  if (!query) {
    searchResultList.value = []
    return
  }

  try {
    const response = await fetch(`${config.apiBaseUrl}/search/${encodeURIComponent(query)}`)
    console.log('请求地址:', `${config.apiBaseUrl}/search/${encodeURIComponent(query)}`)
    const data = await response.json()
    searchResultList.value = data
    console.log('搜索结果:', data)
  } catch (error) {
    console.error('搜索失败:', error)
    searchResultList.value = []
  }
}



// 监听搜索词变化
watch(
  () => search.value,
  (newVal) => {
    if (newVal) {
      doSearchResult(newVal)
    }
  }
)

// 页面加载时执行一次
onMounted(() => {
  if (search.value) {
    doSearchResult(search.value)
  }
})
</script>