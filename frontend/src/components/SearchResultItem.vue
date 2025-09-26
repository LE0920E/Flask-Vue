<template>
    <div class="search-result-item" >
        <a class="search-result-link" :href="info.url">
            <div class="title">{{ info.title }}</div>
            <div class="url">{{ info.url }}</div>
            <div class="desc">{{ info.date }} - {{ info.desc }}</div>

        </a>
       
    </div>
</template>

<script setup>
defineProps(['info'])
</script> 

<style lang="less" scoped>
@import './../theme/base.less';

.search-result-item {

  border-radius: 8px;
  padding: @space-large;
  margin-bottom: @space-normal;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.05);
  transition: all 0.2s ease-in-out;

  &:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0, 0, 0, 0.1);

  }

  .search-result-link {
    color: inherit;
    text-decoration: none;
    display: block;
  }

  .title {
    font-size: 1.4em;
    font-weight: bold;
    color: #2b58e1;
    margin-bottom: 0.3em;
    line-height: 1.3;
  }

  .url {
    font-size: 0.9em;
    color: #19b342;
    margin-bottom: 0.2em;
    overflow: hidden;
    white-space: nowrap;
  }

  .desc {
    font-size: 0.9em;
    color: #5f6368;
    line-height: 1.5;
    max-height: 3.5em;
    overflow: hidden;
    display: -webkit-box;
    -webkit-line-clamp: 2;
    -webkit-box-orient: vertical;
  }
}
</style>