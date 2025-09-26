<template>
  <div class="round-search-bar">
    <input v-model="searchText" class="round-input" @keydown.enter="doSearch">
    <button class="btn-search" @click="doSearch">
        <img class="search-icon" src="./../assets/icon_search.svg">
    </button>
  </div>
</template>

<script setup>
import { ref, defineProps } from 'vue'
import { useRouter } from 'vue-router'
import Util from '@/common/Util'

const props = defineProps({
  search: {
    type: String,
    default: ''
  }
})

const router = useRouter()
const searchText = ref(props.search) // 用 props 初始化 searchText

function doSearch() {
  Util.searchAPI(router, searchText)
}
</script>




<style lang="less" scoped>
@import './../theme/base.less';

.round-search-bar{
    width: 400px;
    position: relative;
    display: inline-block;
}
.round-input{
    outline: none;
    width: 100%;
    height:@round-search-bar-height;
    border-radius:@round-search-bar-border-radius;
    border: solid 1px @color-border-gray;
    padding: 15px;
    box-sizing: border-box;
    font-size: 1.2em;
    
}
.btn-search{
    outline: none;
    height: @round-search-bar-height;
    position: absolute;
    right:0px;
    top: 50%;
    transform: translateY(-50%);
    background: none;
    border: none;
}
.search-icon{
    height: 30px;
    width: 30px;
    margin-right: 10px;
}

    
</style>