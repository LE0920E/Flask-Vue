<template>
<div class="identity-item" >
    <a href="#" @click.prevent="gotoRegister" class="register">注册</a>
</div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router';
const router = useRouter()
function gotoRegister(){
    router.push('/register')
}
</script>

<style scoped>


.register{
    color: rgb(6, 106, 45);
    border-radius: 12px;
}

.identity-item .register:hover{
    background-color: #e0e0e0;
    color: #000;
}

</style>