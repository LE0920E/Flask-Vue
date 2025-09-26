<template>

<div class="news-container">
  <div class="news-list">
    <ul>
      <li v-for="news in newsList":key="news.id">
        <RouterLink replace :to="{
          name:'news_Details',
          query:{
            id:news.id,
            title:news.title,
            content:news.content,
          }
        }">
          {{ news.title }}
        </RouterLink>
      </li>
    </ul>
  </div>
  <div class="news-content">
    <RouterView />
  </div>

  <!-- 注释 -->
</div>



</template>

<script setup lang="ts">
import { reactive } from 'vue';
import { RouterView ,RouterLink} from 'vue-router';
const newsList=reactive(
  [
    {id:"asdf01",title:"新闻01",content:"当前各项工作稳步推进，政策落实成效逐步显现，经济社会发展呈现稳中向好的积极态势。"},
    {id:"asdf02",title:"新闻02",content:"有关部门持续加大工作力度，优化服务举措，全力推动高质量发展取得新进展、新成效。"},
    {id:"asdf03",title:"新闻03",content:"本次会议深入贯彻落实相关部署，聚焦重点任务，为下一步工作开展明确了方向和路径"},
    {id:"asdf04",title:"新闻04",content:"地方各级单位凝心聚力、主动作为，扎实推动各项措施落地见效，切实提升群众获得感和满意度。"},
  ]
)

</script>

<style scoped>
.news-container {
  display: flex;
  height: 100%;
  overflow: auto;
}

.news-list {
  display: flex;
  width: 250px; /* 左侧导航栏固定宽度 */
  padding: 10px;
  overflow-y: auto; /* 内容过多时允许滚动 */
}

.news-list ul {
  overflow-x: auto;
  white-space: nowrap;
  list-style: none;
  padding: 0;
}

.news-list li {
  margin-bottom: 10px;
}

.news-list a {
  
  text-decoration: none;
  color: #7a7a7a;
}

.news-content {
  flex: 1; /* 自动占据剩余空间 */
  padding: 20px;

  border: 1px solid #e0e0e0;
  border-radius: 8px; 
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.05);
}

</style>