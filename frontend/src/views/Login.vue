<template>
  <div class="d-flex justify-content-center align-items-center vh-100 bg-light">
    <div class="card p-4 shadow-sm" style="max-width: 400px;">
      <h3 class="text-center fw-bold mb-4">Login</h3>

      <form @submit.prevent="handleLogin">
        <div class="mb-3">
          <label for="email" class="form-label">Email</label>
          <input type="email" id="email" v-model="form.email" class="form-control" required />
        </div>
        <div class="mb-3">
          <label for="password" class="form-label">Password</label>
          <input type="password" id="password" v-model="form.password" class="form-control" required />
        </div>

        <div v-if="errorMessage" class="alert alert-danger small p-2"> {{ errorMessage }} </div>

        <div class="d-grid">
            <button type="submit" class="btn btn-primary w-100" :disabled="isLoading">
                <span v-if="isLoading" class="spinner-border spinner-border-sm" aria-hidden="true"></span>
                <span v-else>Login</span>
            </button>
        </div>
      </form>
      <p class="text-center mt-3 mb-0"> Don't have an account? <router-link to="/signup">Signup here</router-link> </p>
    </div>
  </div>
</template>

<script>
import axios from 'axios';

export default {
  name: 'LoginPage',
  data() {
    return {
      form: {
          email: '',
          password: ''
      },
      isLoading: false,
      errorMessage: ''
    }
  },
  methods: {
    async handleLogin() {
      this.isLoading = true;
      this.errorMessage = '';

      try {
        const response = await axios.post('http://127.0.0.1:5000/login', this.form);

        const token = response.data.access_token;
        const user = response.data.user;

        localStorage.setItem('authToken', token);
        localStorage.setItem('userRole', user.roles); 

        console.log("Login successful, token stored.");

        if (user.roles === 'admin') {
          this.$router.push('/admin/dashboard');
        } else {
          this.$router.push('/user/dashboard'); 
        }

      } catch (error) {
        if (error.response && error.response.data) {
          this.errorMessage = error.response.data.error || 'Invalid credentials. Please try again.';
        } else {
          this.errorMessage = 'An error occurred. Please check your connection.';
        }
        console.error("Login failed:", error);
      } finally {
        this.isLoading = false;
      }
    }
  }
}
</script>

<style scoped>
.card {
  border: none;
  border-radius: 0.75rem;
}
.vh-100 {
    height: calc(100vh - 72px); 
}
</style>
