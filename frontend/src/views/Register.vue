<template>
  <div class="page-wrapper">
    <div class="login-container">
      <h3>注册</h3>
      <form @submit.prevent="handleLogin">
        <!-- 用户名输入框 -->
        <div class="form-group">
          <label for="username">用户名</label>
          <input type="text" id="username" v-model="username" placeholder="请输入用户名" required>
        </div>

        <!-- 密码输入框 -->
        <div class="form-group">
          <label for="password">密码</label>
          <input type="password" id="password" v-model="password" placeholder="请输入密码" required>
        </div>

        <!-- 注册按钮 -->
        <button type="submit">注册</button>
      </form>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref } from 'vue';
import axios from 'axios';
import router from '@/router';
import config from '@/config'

// 定义响应式变量
const username = ref('');
const password = ref('');

// 处理注册函数
async function handleLogin() {
  const loginData = {
    username: username.value,
    password: password.value
  };

  try {
    // 发送POST请求
    const response = await axios.post(`${config.apiBaseUrl}/register`, loginData);
    
    // 成功后的操作，比如跳转页面或显示成功消息
    console.log('注册成功:', response.data);
    alert("注册成功");
    router.push('/login');
  } catch (error) {
    // 错误处理
    console.error('注册失败:', error);
    alert("注册失败");
  }
}
</script>

<style scoped>

.page-wrapper {
  display: flex;
  justify-content: center; /* 水平居中 */
  align-items: center;      /* 垂直居中 */
  height: 100vh;            /* 占满整个视口高度 */
  background-color: none; /* 可选背景色 */
}
/* 示例样式 */
.login-container {
  max-width: 320px;
  padding: 15px;
  border: 1px solid #ccc;
  border-radius: 5px;
  width: 100%;
}

.form-group {
  margin-bottom: 15px;
}

label {
  display: block;
  margin-bottom: 5px;
}

input[type="text"],
input[type="password"] {
  width: 100%;
  padding: 8px;
  box-sizing: border-box;
}

button {
  width: 100%;
  padding: 10px;
  background-color: #4CAF50;
  color: white;
  border: none;
  cursor: pointer;
  border-radius: 5px;
}

button:hover {
  background-color: #45a049;
}
</style>