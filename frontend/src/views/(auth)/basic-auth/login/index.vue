<template>
  <Auth>
    <div class="mt-8 text-center">
      <h4 class="mb-2.5 text-xl font-semibold text-primary">Welcome Back !</h4>
      <p class="text-base text-default-500">Sign in to continue to Tailwick.</p>
    </div>

    <form @submit.prevent="handleLogin" class="text-left w-full mt-10">
      <div class="mb-4">
        <label for="email" class="block font-medium text-default-900 text-sm mb-2">Email</label>
        <input
          v-model="email"
          type="email"
          id="email"
          class="form-input"
          placeholder="Enter your email"
          style="padding: 0 12px"
          required
        />
      </div>

      <div class="mb-4">
        <RouterLink to="/basic-auth/reset-pass" class="text-primary font-medium text-sm mb-2 float-end">
          Forgot Password ?
        </RouterLink>
        <label for="Password" class="block font-medium text-default-900 text-sm mb-2">Password</label>
        <input
          v-model="password"
          type="password"
          id="Password"
          class="form-input"
          placeholder="Enter Password"
          style="padding: 0 12px"
          required
        />
      </div>

      <div v-if="error" class="mb-4 p-3 rounded bg-red-50 text-red-600 text-sm">
        {{ error }}
      </div>

      <div class="mt-10 text-center">
        <button
          type="submit"
          :disabled="loading"
          class="btn bg-primary text-white w-full disabled:opacity-60"
        >
          {{ loading ? 'Signing in...' : 'Sign In' }}
        </button>
      </div>

      <div class="mt-10 text-center">
        <p class="text-base text-default-500">
          Don't have an Account ?
          <RouterLink
            to="/basic-auth/register"
            class="font-semibold underline hover:text-primary transition duration-200"
          >
            SignUp
          </RouterLink>
        </p>
      </div>
    </form>
  </Auth>
</template>

<script setup lang="ts">
import { ref } from 'vue'
import { useRouter, useRoute, RouterLink } from 'vue-router'
import { Icon } from '@iconify/vue'
import Auth from '@/layouts/auth.vue'
import { useAuthStore } from '@/stores/auth'

const auth = useAuthStore()
const router = useRouter()
const route = useRoute()

const email = ref('')
const password = ref('')
const error = ref('')
const loading = ref(false)

async function handleLogin() {
  error.value = ''
  loading.value = true
  try {
    await auth.login(email.value, password.value)
    const redirect = (route.query.redirect as string) ?? '/dashboard/ecommerce'
    router.push(redirect)
  } catch {
    error.value = 'Email o contraseña incorrectos.'
  } finally {
    loading.value = false
  }
}
</script>
