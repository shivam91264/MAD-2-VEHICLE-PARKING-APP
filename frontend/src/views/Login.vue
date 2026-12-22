<template>
  <Navbar />
  <main class="login-page">
    <div class="container py-4 py-md-5">
      <div class="login-shell mx-auto">
        <div class="row g-0">
          <!-- LEFT: BRAND & CONTEXT PANEL -->
          <div class="col-lg-5 brand-panel">
            <div class="brand-panel-inner">
              <!-- Brand Mark -->
              <div class="brand-mark-row">
                <div class="brand-logo" aria-hidden="true">P</div>
                <div>
                  <div class="brand-name">Vehicle Parking</div>
                  <div class="brand-sub">Parking Management Portal</div>
                </div>
              </div>

              <!-- Value Copy -->
              <div class="brand-copy">
                <h2 class="brand-title">Welcome back to simpler parking.</h2>
                <p class="brand-text mb-0">
                  Sign in to check open spots, handle your bookings, or manage
                  your parking lots from one place.
                </p>
              </div>

              <!-- Role Overview (desktop only so mobile stays compact) -->
              <div class="role-cards d-none d-lg-flex">
                <div class="role-card">
                  <div class="role-icon">
                    <i class="bi bi-car-front-fill"></i>
                  </div>
                  <div>
                    <div class="role-title">Drivers</div>
                    <p class="role-desc mb-0">
                      Search lots, book a spot, and track past visits.
                    </p>
                  </div>
                </div>

                <div class="role-card">
                  <div class="role-icon">
                    <i class="bi bi-grid"></i>
                  </div>
                  <div>
                    <div class="role-title">Administrators</div>
                    <p class="role-desc mb-0">
                      Manage lots, watch spot usage, and download reports.
                    </p>
                  </div>
                </div>
              </div>

              <!-- Subtle Footer Highlights (desktop only) -->
              <div class="brand-footer d-none d-lg-flex">
                <span class="footer-chip">
                  <i class="bi bi-check-circle-fill"></i>
                  Live availability
                </span>
                <span class="footer-chip">
                  <i class="bi bi-check-circle-fill"></i>
                  Clear hourly rates
                </span>
              </div>
            </div>
          </div>

          <!-- RIGHT: LOGIN FORM PANEL -->
          <div class="col-lg-7 form-panel">
            <div class="form-panel-inner">
              <div class="form-header">
                <span class="eyebrow-pill mb-3">
                  <i class="bi bi-shield-check"></i>
                  Sign in
                </span>
                <h1 class="form-title">Login to your account</h1>
                <p class="form-subtitle mb-0">
                  Enter your email and password to open your dashboard.
                </p>
              </div>

              <form @submit.prevent="handleLogin" class="login-form">
                <!-- Email -->
                <div class="mb-3">
                  <label for="email" class="form-label field-label">
                    Email
                  </label>
                  <div class="input-group custom-input-group">
                    <span class="input-group-text">
                      <i class="bi bi-envelope"></i>
                    </span>
                    <input
                      type="email"
                      id="email"
                      v-model="form.email"
                      class="form-control field-input"
                      placeholder="you@example.com"
                      autocomplete="email"
                      required
                    />
                  </div>
                </div>

                <!-- Password -->
                <div class="mb-4">
                  <label for="password" class="form-label field-label">
                    Password
                  </label>
                  <div class="input-group custom-input-group">
                    <span class="input-group-text">
                      <i class="bi bi-lock"></i>
                    </span>
                    <input
                      type="password"
                      id="password"
                      v-model="form.password"
                      class="form-control field-input"
                      placeholder="Enter your password"
                      autocomplete="current-password"
                      required
                    />
                  </div>
                </div>

                <!-- Error Banner -->
                <div
                  v-if="errorMessage"
                  class="alert-banner alert-banner-danger mb-4"
                  role="alert"
                >
                  <i class="bi bi-exclamation-triangle-fill"></i>
                  <span>{{ errorMessage }}</span>
                </div>

                <!-- Submit Button -->
                <div class="d-grid">
                  <button
                    type="submit"
                    class="btn btn-login w-100"
                    :disabled="isLoading"
                  >
                    <template v-if="isLoading">
                      <span
                        class="spinner-border spinner-border-sm me-2"
                        aria-hidden="true"
                      ></span>
                      <span>Signing in...</span>
                    </template>
                    <template v-else>
                      <span>Login</span>
                      <i class="bi bi-arrow-right ms-2"></i>
                    </template>
                  </button>
                </div>
              </form>

              <!-- Signup Footer -->
              <div class="signup-footer">
                <p class="mb-0">
                  Don't have an account?
                  <router-link to="/signup" class="signup-link">
                    Signup here
                  </router-link>
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>

      <!-- Quiet Reassurance Note -->
      <p class="page-footnote text-center mb-0">
        <i class="bi bi-info-circle"></i>
        <span>
          Both drivers and admins sign in here. You will be taken to the right
          dashboard automatically.
        </span>
      </p>
    </div>
  </main>
</template>

<script>
import Navbar from '../components/Navbar.vue';
import axios from 'axios';
import { API_BASE_URL } from '../api';

export default {
  name: 'LoginPage',
  components: {
    Navbar
  },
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
        const response = await axios.post(`${API_BASE_URL}/login`, this.form);

        const token = response.data.access_token;
        const user = response.data.user;

        localStorage.setItem('authToken', token);
        localStorage.setItem('userRole', user.roles); 

        console.log("Login successful, token stored.");

        const redirect = this.$route.query.redirect;
        if (
          user.roles !== 'admin' &&
          typeof redirect === 'string' &&
          redirect.startsWith('/') &&
          !redirect.startsWith('//')
        ) {
          this.$router.push(redirect);
        } else if (user.roles === 'admin') {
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
/* Page Shell & Shared Design Tokens */
.login-page {
  --brand-navy: #172554;
  --brand-blue: #2563eb;
  --brand-blue-hover: #1d4ed8;
  --brand-blue-soft: #eff6ff;
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --text-primary: #1e293b;
  --text-secondary: #64748b;
  --border-subtle: #e2e8f0;
  --danger: #dc2626;
  --danger-soft: #fef2f2;
  --danger-border: #fecaca;
  --radius-card: 20px;
  --radius-input: 10px;
  --radius-btn: 10px;

  min-height: calc(100vh - 72px);
  display: flex;
  align-items: center;
  justify-content: center;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  color: var(--text-primary);
  background-color: var(--bg-page);
  background-image:
    radial-gradient(circle at 12% 18%, rgba(37, 99, 235, 0.06), transparent 42%),
    radial-gradient(circle at 88% 82%, rgba(23, 37, 84, 0.05), transparent 45%);
  overflow-x: hidden;
}

/* Main Split Card */
.login-shell {
  width: 100%;
  max-width: 960px;
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow:
    0 1px 2px rgba(15, 23, 42, 0.04),
    0 16px 40px rgba(15, 23, 42, 0.07);
  overflow: hidden;
}

/* Left Brand Panel */
.brand-panel {
  position: relative;
  background:
    radial-gradient(circle at 90% 10%, rgba(37, 99, 235, 0.42), transparent 55%),
    linear-gradient(155deg, #172554 0%, #1e3a8a 100%);
  color: #ffffff;
}

.brand-panel-inner {
  height: 100%;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  gap: 2rem;
  padding: 2.5rem 2.25rem;
}

.brand-mark-row {
  display: flex;
  align-items: center;
  gap: 0.85rem;
}

.brand-logo {
  flex-shrink: 0;
  width: 44px;
  height: 44px;
  border-radius: 12px;
  background-color: rgba(255, 255, 255, 0.14);
  border: 1px solid rgba(255, 255, 255, 0.25);
  color: #ffffff;
  font-size: 1.25rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
}

.brand-name {
  font-size: 1.02rem;
  font-weight: 700;
  line-height: 1.2;
  color: #ffffff;
}

.brand-sub {
  font-size: 0.78rem;
  color: #bfdbfe;
  margin-top: 0.12rem;
}

.brand-title {
  font-size: clamp(1.45rem, 2.2vw, 1.8rem);
  font-weight: 700;
  line-height: 1.22;
  letter-spacing: -0.02em;
  color: #ffffff;
  margin-bottom: 0.75rem;
}

.brand-text {
  font-size: 0.93rem;
  line-height: 1.6;
  color: #dbeafe;
}

.role-cards {
  flex-direction: column;
  gap: 0.75rem;
}

.role-card {
  display: flex;
  align-items: flex-start;
  gap: 0.85rem;
  padding: 0.9rem 1rem;
  border-radius: 12px;
  background-color: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.14);
}

.role-icon {
  flex-shrink: 0;
  width: 34px;
  height: 34px;
  border-radius: 9px;
  background-color: rgba(255, 255, 255, 0.14);
  color: #bfdbfe;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.98rem;
}

.role-title {
  font-size: 0.88rem;
  font-weight: 600;
  color: #ffffff;
  margin-bottom: 0.12rem;
}

.role-desc {
  font-size: 0.8rem;
  line-height: 1.45;
  color: #dbeafe;
}

.brand-footer {
  flex-wrap: wrap;
  gap: 0.55rem 1.1rem;
  padding-top: 1.25rem;
  border-top: 1px solid rgba(255, 255, 255, 0.14);
}

.footer-chip {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.8rem;
  font-weight: 500;
  color: #e2e8f0;
}

.footer-chip i {
  color: #4ade80;
  font-size: 0.85rem;
}

/* Right Form Panel */
.form-panel {
  background-color: var(--bg-card);
  display: flex;
  align-items: center;
}

.form-panel-inner {
  width: 100%;
  max-width: 440px;
  margin: 0 auto;
  padding: 2.75rem 2.25rem;
}

.form-header {
  margin-bottom: 1.85rem;
}

.eyebrow-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.76rem;
  font-weight: 600;
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  padding: 0.3rem 0.75rem;
  border-radius: 999px;
}

.form-title {
  font-size: clamp(1.45rem, 2.4vw, 1.8rem);
  font-weight: 700;
  line-height: 1.22;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  margin-bottom: 0.4rem;
}

.form-subtitle {
  font-size: 0.93rem;
  line-height: 1.5;
  color: var(--text-secondary);
}

/* Form Controls */
.field-label {
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 0.45rem;
}

.field-input {
  min-height: 46px;
  font-size: 0.94rem;
  color: var(--text-primary);
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  padding: 0.6rem 0.9rem;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}

.field-input::placeholder {
  color: #94a3b8;
}

.field-input:focus {
  border-color: var(--brand-blue);
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
  outline: none;
}

.custom-input-group > .input-group-text {
  background-color: #f8fafc;
  border: 1px solid #cbd5e1;
  border-right: 0;
  color: var(--text-secondary);
  border-top-left-radius: var(--radius-input);
  border-bottom-left-radius: var(--radius-input);
  border-top-right-radius: 0;
  border-bottom-right-radius: 0;
  padding: 0.5rem 0.9rem;
}

.custom-input-group > .field-input {
  border-top-left-radius: 0;
  border-bottom-left-radius: 0;
  border-top-right-radius: var(--radius-input);
  border-bottom-right-radius: var(--radius-input);
}

.custom-input-group:focus-within > .input-group-text {
  border-color: var(--brand-blue);
  color: var(--brand-blue);
}

.custom-input-group > .field-input:focus {
  position: relative;
  z-index: 2;
}

/* Error Alert */
.alert-banner {
  display: flex;
  align-items: flex-start;
  gap: 0.65rem;
  padding: 0.8rem 0.95rem;
  border-radius: 10px;
  font-size: 0.87rem;
  line-height: 1.45;
  border: 1px solid transparent;
}

.alert-banner-danger {
  background-color: var(--danger-soft);
  border-color: var(--danger-border);
  color: #991b1b;
}

.alert-banner-danger i {
  color: var(--danger);
  font-size: 1rem;
  margin-top: 0.12rem;
  flex-shrink: 0;
}

/* Submit Button */
.btn-login {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 46px;
  font-size: 0.95rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
  transition: background-color 0.15s ease, border-color 0.15s ease,
    box-shadow 0.15s ease, transform 0.15s ease;
}

.btn-login:hover:not(:disabled) {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.28);
  transform: translateY(-1px);
}

.btn-login:disabled {
  background-color: #93c5fd;
  border-color: #93c5fd;
  color: #ffffff;
  cursor: not-allowed;
  box-shadow: none;
}

/* Signup Footer */
.signup-footer {
  margin-top: 1.65rem;
  padding-top: 1.35rem;
  border-top: 1px solid #f1f5f9;
  text-align: center;
  font-size: 0.9rem;
  color: var(--text-secondary);
}

.signup-link {
  color: var(--brand-blue);
  font-weight: 600;
  text-decoration: none;
  margin-left: 0.2rem;
  transition: color 0.15s ease;
}

.signup-link:hover {
  color: var(--brand-blue-hover);
  text-decoration: underline;
}

/* Quiet Note Below Card */
.page-footnote {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 0.45rem;
  margin-top: 1.15rem;
  font-size: 0.82rem;
  color: var(--text-secondary);
}

.page-footnote i {
  font-size: 0.86rem;
  flex-shrink: 0;
}

/* Responsive Adjustments */
@media (max-width: 991.98px) {
  .login-shell {
    max-width: 520px;
  }

  .brand-panel-inner {
    gap: 1.15rem;
    padding: 1.75rem 1.75rem 1.6rem;
  }

  .brand-title {
    font-size: 1.35rem;
    margin-bottom: 0.45rem;
  }

  .brand-text {
    font-size: 0.88rem;
  }

  .form-panel-inner {
    max-width: none;
    padding: 2rem 1.75rem;
  }
}

@media (max-width: 575.98px) {
  .login-page {
    align-items: flex-start;
  }

  .brand-panel-inner {
    padding: 1.5rem 1.35rem 1.35rem;
  }

  .form-panel-inner {
    padding: 1.75rem 1.35rem 1.6rem;
  }

  .form-header {
    margin-bottom: 1.5rem;
  }

  .page-footnote {
    align-items: flex-start;
    text-align: left !important;
    padding: 0 0.25rem;
  }
}
</style>