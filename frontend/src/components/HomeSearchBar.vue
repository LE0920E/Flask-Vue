<template>
    <div class="home-search-bar">
        <input class="input-search" v-model="searchText" @keydown.enter="doSearch">
        <button class="bnt-search" @click="doSearch">搜索</button>
    </div>
    
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import Util from '@/common/Util'

const router = useRouter()
const searchText = ref('')

function doSearch() {
    Util.searchAPI(router,searchText)
  
}
</script>

<style lang="less" scoped>

@import './../theme/base.less';

.home-search-bar{
    max-width: 650px;
    margin: 20px 10px;
    
}
.input-search{
    outline: none;
    width: 60%;
    height: @home-search-height;
    box-sizing: border-box;
    border: solid 1px @color-border-gray;
    vertical-align: bottom;
    font-size: 1.2em;

    border-top-left-radius: @home-search-border-radius;
    border-bottom-left-radius: @home-search-border-radius;
    padding: 15px;
}
.bnt-search{
    width: 40%;
    height: @home-search-height;
    box-sizing: border-box;
    background-color: @color-primary;
    color: white;
    font-size: 1.6em;
    border: none;

    border-top-right-radius: @home-search-border-radius;
    border-bottom-right-radius: @home-search-border-radius;
}
</style>