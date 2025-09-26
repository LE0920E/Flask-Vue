<template>
<div class="identity-item" >
    <a href="#" @click.prevent="gotoLogin" class="login">登录</a>
</div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router';
const router = useRouter()
function gotoLogin(){
    router.push('/login')
}
</script>

<style scoped>


.login{
    color: rgb(6, 106, 45);
    border-radius: 12px;
}

.identity-item .login:hover{
    background-color: #e0e0e0;
    color: #000;
}

</style>