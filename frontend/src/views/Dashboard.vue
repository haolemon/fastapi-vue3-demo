<script setup>
import { onMounted, ref } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage, ElMessageBox } from 'element-plus'
import { useUserStore } from '../stores/user'

const router = useRouter()
const userStore = useUserStore()
const loading = ref(false)

onMounted(async () => {
  if (!userStore.userInfo) {
    loading.value = true
    try {
      await userStore.fetchUserInfo()
    } catch {
      userStore.logout()
      router.push('/login')
    } finally {
      loading.value = false
    }
  }
})

async function handleLogout() {
  try {
    await ElMessageBox.confirm('确定要退出登录吗？', '提示', {
      confirmButtonText: '确定',
      cancelButtonText: '取消',
      type: 'warning',
    })
    userStore.logout()
    ElMessage.success('已退出登录')
    router.push('/login')
  } catch {
    // cancel
  }
}
</script>

<template>
  <div class="dashboard">
    <el-container style="height: 100vh">
      <el-header class="dashboard-header">
        <span class="header-title">FastAPI + Vue3 Demo</span>
        <div class="header-right">
          <el-dropdown v-if="userStore.userInfo" @command="handleLogout">
            <span class="user-info">
              <el-avatar :size="32">{{ userStore.userName.charAt(0) }}</el-avatar>
              <span class="user-name">{{ userStore.userName }}</span>
            </span>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item command="logout">退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </el-header>
      <el-main class="dashboard-main">
        <el-card v-loading="loading" shadow="never">
          <template #header>
            <span>用户信息</span>
          </template>
          <el-descriptions v-if="userStore.userInfo" :column="2" border>
            <el-descriptions-item label="账号">{{ userStore.userInfo.account }}</el-descriptions-item>
            <el-descriptions-item label="真实姓名">{{ userStore.userInfo.real_name || '-' }}</el-descriptions-item>
            <el-descriptions-item label="邮箱">{{ userStore.userInfo.email || '-' }}</el-descriptions-item>
            <el-descriptions-item label="手机号">{{ userStore.userInfo.phone || '-' }}</el-descriptions-item>
          </el-descriptions>
        </el-card>
      </el-main>
    </el-container>
  </div>
</template>

<style scoped>
.dashboard-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: #fff;
  border-bottom: 1px solid #e4e7ed;
  padding: 0 24px;
}
.header-title {
  font-size: 18px;
  font-weight: 600;
  color: #303133;
}
.header-right {
  display: flex;
  align-items: center;
}
.user-info {
  display: flex;
  align-items: center;
  gap: 8px;
  cursor: pointer;
}
.user-name {
  font-size: 14px;
  color: #606266;
}
.dashboard-main {
  background-color: #f5f7fa;
}
</style>
