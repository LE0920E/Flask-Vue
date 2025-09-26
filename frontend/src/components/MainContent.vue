<template>
    <div class="main-content">
        <RouterView />
    </div>
</template>

<script>
import { RouterView,RouterLink } from 'vue-router';

</script>

<style scoped>
.main-content {
  max-width: 650px;             /* 宽度为主容器的30% */
  width: 100%;
  margin: 20px 10px;
  border: 2px solid rgb(136, 136, 136); /* 黑色边框 */
  box-sizing: border-box;  /* 确保边框宽度不会增加到设定尺寸之外 */
  padding: 10px;
  border-radius: 20px;



}
</style>