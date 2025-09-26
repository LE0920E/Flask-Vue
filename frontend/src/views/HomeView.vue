<template>
<div class="identity-wrapper">
<HomeLogin class="identity-item"/>
<HomeRegister class="identity-item"/>
</div>
<div class="logo-search-bar">
  <MySearchLogo class="my-search-logo"/>
</div>
<div class="home-search">
  <HomeSearchBar class="home-search-bar"/>
</div>
<div class="navigate-bar-div">
  <NavigateBar class="navigate-bar"/>
</div>
<div class="main-content-div">
  <MainContent class="main-content"/>
</div>

</template>

<script setup>
import MySearchLogo from '@/components/MySearchLogo.vue';
import HomeSearchBar from '@/components/HomeSearchBar.vue';
import NavigateBar from '@/components/NavigateBar.vue';
import MainContent from '@/components/MainContent.vue';
import HomeLogin from '@/components/HomeLogin.vue';
import HomeRegister from '@/components/HomeRegister.vue';



</script>

<style scoped>

   .my-search-logo{
    margin: auto;
    margin-top: 60px;
   }
  
  .home-search-bar{
    margin: auto;
    margin-top: 20px;
  }
  .navigate-bar{
    display: flex;
    justify-content: center;
    gap: 60px;
    padding: 10px;
    margin: auto;
    margin-top: 15px;
  }
  .main-content-div {
    display: flex;
    justify-content: center; /* 水平居中 */
    width: 100%;             /* 确保容器宽度覆盖整个可用空间 */
    height: 162%;
    position: relative;      /* 保证子元素相对此容器定位 */
  }

  .identity-wrapper {
    display: flex;
    justify-content: right;
    position: absolute;
    z-index: 10;
    right: 0;
  }
  .identity-item{
    flex: 0 0 auto;
    padding-top: 8px;
    padding-right: 15px;
  }
</style>