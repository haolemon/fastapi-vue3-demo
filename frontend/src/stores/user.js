import { defineStore } from 'pinia'
import { login, register, getUserInfo } from '../api'

export const useUserStore = defineStore('user', {
  state: () => ({
    token: localStorage.getItem('access_token') || '',
    userInfo: null,
  }),
  getters: {
    isLoggedIn: (state) => !!state.token,
    userName: (state) => state.userInfo?.real_name || state.userInfo?.account || '',
  },
  actions: {
    async loginAction(loginData) {
      const res = await login(loginData)
      this.token = res.access_token
      localStorage.setItem('access_token', res.access_token)
      await this.fetchUserInfo()
    },
    async registerAction(registerData) {
      const res = await register(registerData)
      this.token = res.access_token
      localStorage.setItem('access_token', res.access_token)
      await this.fetchUserInfo()
    },
    async fetchUserInfo() {
      const res = await getUserInfo()
      this.userInfo = res
    },
    logout() {
      this.token = ''
      this.userInfo = null
      localStorage.removeItem('access_token')
    },
  },
})