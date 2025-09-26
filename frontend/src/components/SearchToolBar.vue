<template>
    <div class="search-tool-bar">
        <MySearchLogo class="logo" @click="goHome"/>
        
        <!-- <img src="./../assets/mysearch_logo_small.png" class="logo" @click="goHome"> -->
        <RoundSearchBar :search="search" />
    </div>
  
</template>

<script setup>
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import RoundSearchBar from '@/components/RoundSearchBar.vue'
import MySearchLogo from '@/components/MySearchLogo.vue';

const route = useRoute()
const router = useRouter()

const search = computed(() => {
  return route.params.searchText || ''
})

function goHome() {
  router.push('/')
}
</script>

<style lang="less" scoped>

@import './../theme/base.less';
.search-tool-bar{
    text-align: left;
    padding-left: 10px;
    padding-bottom: 20px;
    padding-top:15px;
    border-bottom: solid 1px @color-border-gray;
    display: flex;
    
}
.logo{
    display: flex;
    font-size: 1em;
    align-items: center;
    justify-content: center;
    height: @round-search-bar-height;
    vertical-align: middle;
    margin-right: 20px;
    
    
}
.round-search-bar{
    
}


</style>