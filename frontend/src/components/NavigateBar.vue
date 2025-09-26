<template>
<div class="navigate-bar">
    <RouterLink replace to="/" class="links">首页</RouterLink>
    <RouterLink replace to="/news" class="links">新闻</RouterLink>
    <RouterLink replace to="/about" class="links">关于</RouterLink>
</div>
</template>

<script>
import { RouterLink } from 'vue-router';

</script>

<style scoped>
    .navigate-bar .links{
        color: #117730;               /* 字体颜色 */
        padding: 8px 16px;         /* 内边距 */
        border-radius: 20px;       /* 圆角矩形 */
        text-decoration: none;     /* 去掉下划线 */
        transition: all 0.3s ease;
    }
    .navigate-bar .links:hover {
        background-color: #e0e0e0;
        color: #000;
    }
</style>