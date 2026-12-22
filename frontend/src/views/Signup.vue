<template>
  <div class="register-page-wrapper">
    <Navbar />

    <main class="register-page">
      <div class="container py-4 py-md-5">
        <div class="register-shell mx-auto">
          <div class="row g-0">
            <!-- LEFT: BRAND & OVERVIEW PANEL -->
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

                <!-- Intro Copy -->
                <div class="brand-copy">
                  <h2 class="brand-title">Create your driver account.</h2>
                  <p class="brand-text mb-0">
                    Sign up once to browse nearby lots, reserve spaces ahead of
                    time, and keep all your bookings in one place.
                  </p>
                </div>

                <!-- Highlights (desktop only so mobile reaches form fast) -->
                <div class="feature-cards d-none d-lg-flex">
                  <div class="feature-card-item">
                    <div class="feature-icon">
                      <i class="bi bi-geo-alt-fill"></i>
                    </div>
                    <div>
                      <div class="feature-title">Find open spots</div>
                      <p class="feature-desc mb-0">
                        Check nearby parking lots and live availability before
                        you drive out.
                      </p>
                    </div>
                  </div>

                  <div class="feature-card-item">
                    <div class="feature-icon">
                      <i class="bi bi-calendar-check"></i>
                    </div>
                    <div>
                      <div class="feature-title">Flexible booking plans</div>
                      <p class="feature-desc mb-0">
                        Choose hourly, monthly, or long-term options around your
                        schedule.
                      </p>
                    </div>
                  </div>

                  <div class="feature-card-item">
                    <div class="feature-icon">
                      <i class="bi bi-journal-text"></i>
                    </div>
                    <div>
                      <div class="feature-title">Saved booking history</div>
                      <p class="feature-desc mb-0">
                        Check past visits, timings, and charges anytime from
                        your dashboard.
                      </p>
                    </div>
                  </div>
                </div>

                <!-- Footer Chips (desktop only) -->
                <div class="brand-footer d-none d-lg-flex">
                  <span class="footer-chip">
                    <i class="bi bi-check-circle-fill"></i>
                    Quick setup
                  </span>
                  <span class="footer-chip">
                    <i class="bi bi-check-circle-fill"></i>
                    Ready right after login
                  </span>
                </div>
              </div>
            </div>

            <!-- RIGHT: REGISTRATION FORM PANEL -->
            <div class="col-lg-7 form-panel">
              <div class="form-panel-inner">
                <div class="form-header">
                  <span class="eyebrow-pill mb-3">
                    <i class="bi bi-person-plus"></i>
                    Sign up
                  </span>
                  <h1 class="form-title">Create Your Account</h1>
                  <p class="form-subtitle mb-0">
                    Fill in your details below to get started.
                  </p>
                </div>

                <form @submit.prevent="registerUser" class="register-form">
                  <!-- Row 1: Full Name & Phone Number -->
                  <div class="row g-3 mb-3">
                    <div class="col-sm-6">
                      <label for="fullName" class="form-label field-label">
                        Full Name <span class="required-mark">*</span>
                      </label>
                      <div class="input-group custom-input-group">
                        <span class="input-group-text" aria-hidden="true">
                          <i class="bi bi-person"></i>
                        </span>
                        <input
                          type="text"
                          id="fullName"
                          v-model="form.fullName"
                          class="form-control field-input"
                          placeholder="e.g., Rohan Kumar"
                          autocomplete="name"
                          required
                        />
                      </div>
                    </div>

                    <div class="col-sm-6">
                      <label for="phone" class="form-label field-label">
                        Phone Number <span class="required-mark">*</span>
                      </label>
                      <div class="input-group custom-input-group">
                        <span class="input-group-text" aria-hidden="true">
                          <i class="bi bi-telephone"></i>
                        </span>
                        <input
                          type="tel"
                          id="phone"
                          v-model="form.phone"
                          class="form-control field-input"
                          placeholder="e.g., 98765 43210"
                          autocomplete="tel"
                          required
                        />
                      </div>
                    </div>
                  </div>

                  <!-- Row 2: Email -->
                  <div class="mb-3">
                    <label for="email" class="form-label field-label">
                      Email <span class="required-mark">*</span>
                    </label>
                    <div class="input-group custom-input-group">
                      <span class="input-group-text" aria-hidden="true">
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

                  <!-- Row 3: Address & Pin Code -->
                  <div class="row g-3 mb-3 align-items-start">
                    <div class="col-sm-8">
                      <label for="address" class="form-label field-label">
                        Address <span class="required-mark">*</span>
                      </label>
                      <div
                        class="input-group custom-input-group textarea-input-group"
                      >
                        <span
                          class="input-group-text textarea-addon"
                          aria-hidden="true"
                        >
                          <i class="bi bi-building"></i>
                        </span>
                        <textarea
                          id="address"
                          v-model="form.address"
                          class="form-control field-input field-textarea"
                          rows="2"
                          placeholder="Street, area, and city"
                          autocomplete="street-address"
                          required
                        ></textarea>
                      </div>
                    </div>

                    <div class="col-sm-4">
                      <label for="pinCode" class="form-label field-label">
                        Pin Code <span class="required-mark">*</span>
                      </label>
                      <div class="input-group custom-input-group">
                        <span class="input-group-text" aria-hidden="true">
                          <i class="bi bi-pin-map"></i>
                        </span>
                        <input
                          type="text"
                          id="pinCode"
                          v-model="form.pinCode"
                          class="form-control field-input"
                          placeholder="411001"
                          autocomplete="postal-code"
                          required
                        />
                      </div>
                      <span class="field-hint d-block mt-1">
                        Area postal code
                      </span>
                    </div>
                  </div>

                  <!-- Row 4: Password -->
                  <div class="mb-4">
                    <label for="password" class="form-label field-label">
                      Password <span class="required-mark">*</span>
                    </label>
                    <div class="input-group custom-input-group">
                      <span class="input-group-text" aria-hidden="true">
                        <i class="bi bi-lock"></i>
                      </span>
                      <input
                        type="password"
                        id="password"
                        v-model="form.password"
                        class="form-control field-input"
                        placeholder="Create a password"
                        autocomplete="new-password"
                        required
                      />
                    </div>
                    <span class="field-hint d-block mt-1">
                      Choose a password you can remember easily and keep private.
                    </span>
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
                      class="btn btn-primary btn-register w-100"
                      :disabled="isLoading"
                    >
                      <template v-if="isLoading">
                        <span
                          class="spinner-border spinner-border-sm me-2"
                          aria-hidden="true"
                        ></span>
                        <span>Creating account...</span>
                      </template>
                      <template v-else>
                        <span>Register</span>
                        <i
                          class="bi bi-arrow-right ms-2"
                          aria-hidden="true"
                        ></i>
                      </template>
                    </button>
                  </div>
                </form>

                <!-- Login Footer -->
                <div class="login-footer">
                  <p class="mb-0">
                    Already have an account?
                    <router-link to="/login" class="login-link">
                      Login here
                    </router-link>
                  </p>
                </div>
              </div>
            </div>
          </div>
        </div>

        <!-- Quiet Reassurance Note -->
        <p class="page-footnote text-center mb-0">
          <i class="bi bi-info-circle" aria-hidden="true"></i>
          <span>
            Accounts created here are set up for drivers. You can start booking
            parking as soon as you sign in.
          </span>
        </p>
      </div>
    </main>

    <!-- REGISTRATION SUCCESS MODAL -->
    <div class="modal fade" id="registerSuccessModal" tabindex="-1">
      <div class="modal-dialog modal-dialog-centered custom-modal-dialog">
        <div class="modal-content custom-modal-content">
          <div
            class="modal-body custom-modal-body text-center position-relative"
          >
            <button
              type="button"
              class="btn-close modal-close-btn"
              data-bs-dismiss="modal"
              aria-label="Close"
            ></button>

            <div class="success-circle mx-auto mb-3">
              <i class="bi bi-check2"></i>
            </div>

            <h3 class="modal-heading mb-2">Registration Successful!</h3>
            <p class="modal-subtext mb-4">
              Your account has been created. Sign in with your email and
              password to start booking spots.
            </p>

            <div
              v-if="form.fullName || form.email"
              class="modal-recap text-start mb-4"
            >
              <div v-if="form.fullName" class="recap-row">
                <span class="recap-key">Name</span>
                <span class="recap-val">{{ form.fullName }}</span>
              </div>
              <div v-if="form.email" class="recap-row mb-0">
                <span class="recap-key">Email</span>
                <span class="recap-val">{{ form.email }}</span>
              </div>
            </div>

            <button
              type="button"
              class="btn btn-primary btn-register w-100"
              @click="goToLogin"
            >
              <span>Go to Login</span>
              <i class="bi bi-arrow-right ms-2" aria-hidden="true"></i>
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import Navbar from '../components/Navbar.vue';
import axios from 'axios';
import { Modal } from 'bootstrap';
import { API_BASE_URL } from '../api';

export default {
  name: "RegisterPage",
  components: {
    Navbar
  },
  data() {
    return {
      form: {
        fullName: "",
        email: "",
        password: "",
        phone: "",
        address: "",
        pinCode: ""
      },
      isLoading: false,
      errorMessage: "",
      successModal: null, 
    };
  },
  mounted() {
    const modalEl = document.getElementById('registerSuccessModal');
    if (modalEl) {
        this.successModal = new Modal(modalEl);
    }
  },
  methods: {
    async registerUser() {
      this.isLoading = true;
      this.errorMessage = "";

      try {
        const payload = {
          full_name: this.form.fullName,
          email: this.form.email,
          password: this.form.password,
          phone: this.form.phone,
          address: this.form.address,
          pin_code: this.form.pinCode,
          role: "user"
        };

        const response = await axios.post(`${API_BASE_URL}/register`, payload);

        if (response.status === 201) {
            console.log("Registration successful:", response.data.message);
            if (this.successModal) {
                this.successModal.show();
            }
        }

      } catch (err) {
        if (err.response && err.response.data) {
          this.errorMessage = err.response.data.error || "Registration failed. Please try again.";
        } else {
          this.errorMessage = "An unknown error occurred.";
        }
        console.error("Registration failed:", err);
      } finally {
        this.isLoading = false;
      }
    },
    goToLogin() {
        if (this.successModal) {
            this.successModal.hide();
        }
        this.$router.push("/login");
    }
  },
};
</script>

<style scoped>
/* Shell & Shared Design Tokens */
.register-page-wrapper {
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

  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: var(--bg-page);
}

.register-page {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  min-height: calc(100vh - 72px);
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
.register-shell {
  width: 100%;
  max-width: 1020px;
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

.feature-cards {
  flex-direction: column;
  gap: 0.75rem;
}

.feature-card-item {
  display: flex;
  align-items: flex-start;
  gap: 0.85rem;
  padding: 0.88rem 1rem;
  border-radius: 12px;
  background-color: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.14);
}

.feature-icon {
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

.feature-title {
  font-size: 0.88rem;
  font-weight: 600;
  color: #ffffff;
  margin-bottom: 0.12rem;
}

.feature-desc {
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
  padding: 2.35rem 2.5rem;
}

.form-header {
  margin-bottom: 1.6rem;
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
  margin-bottom: 0.35rem;
}

.form-subtitle {
  font-size: 0.93rem;
  line-height: 1.5;
  color: var(--text-secondary);
}

/* Form Controls */
.field-label {
  font-size: 0.855rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 0.4rem;
}

.required-mark {
  color: var(--danger);
}

.field-input {
  min-height: 46px;
  font-size: 0.93rem;
  color: var(--text-primary);
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  padding: 0.58rem 0.88rem;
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

.field-textarea {
  min-height: 70px;
  resize: vertical;
  line-height: 1.5;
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
  padding: 0.5rem 0.82rem;
}

.textarea-input-group > .textarea-addon {
  align-items: flex-start;
  padding-top: 0.72rem;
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

.field-hint {
  font-size: 0.78rem;
  line-height: 1.4;
  color: var(--text-secondary);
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
.btn-register {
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

.btn-register:hover:not(:disabled) {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.28);
  transform: translateY(-1px);
}

.btn-register:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.28);
}

.btn-register:disabled {
  background-color: #93c5fd;
  border-color: #93c5fd;
  color: #ffffff;
  cursor: not-allowed;
  box-shadow: none;
}

/* Login Footer */
.login-footer {
  margin-top: 1.45rem;
  padding-top: 1.25rem;
  border-top: 1px solid #f1f5f9;
  text-align: center;
  font-size: 0.9rem;
  color: var(--text-secondary);
}

.login-link {
  color: var(--brand-blue);
  font-weight: 600;
  text-decoration: none;
  margin-left: 0.2rem;
  transition: color 0.15s ease;
}

.login-link:hover {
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

/* Success Modal (preserves Bootstrap .modal.fade lifecycle) */
.custom-modal-dialog {
  max-width: 420px;
}

.custom-modal-content {
  border: 1px solid #e2e8f0;
  border-radius: 20px;
  box-shadow: 0 24px 48px rgba(15, 23, 42, 0.22);
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  overflow: hidden;
}

.custom-modal-body {
  padding: 2.15rem 1.75rem 1.75rem;
}

.modal-close-btn {
  position: absolute;
  top: 1rem;
  right: 1rem;
  opacity: 0.65;
  transition: opacity 0.15s ease;
}

.modal-close-btn:hover {
  opacity: 1;
}

.success-circle {
  width: 64px;
  height: 64px;
  border-radius: 50%;
  background-color: #f0fdf4;
  border: 1px solid #bbf7d0;
  color: #16a34a;
  font-size: 2.15rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-heading {
  font-size: 1.35rem;
  font-weight: 700;
  color: #172554;
}

.modal-subtext {
  font-size: 0.92rem;
  line-height: 1.55;
  color: #64748b;
}

.modal-recap {
  background-color: #f8fafc;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  padding: 0.85rem 1.05rem;
}

.recap-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  font-size: 0.86rem;
  margin-bottom: 0.45rem;
}

.recap-key {
  color: #64748b;
  flex-shrink: 0;
}

.recap-val {
  color: #1e293b;
  font-weight: 600;
  text-align: right;
  word-break: break-word;
}

/* Modal button fallback colors */
.custom-modal-content .btn-register {
  background-color: #2563eb;
  border-color: #2563eb;
  color: #ffffff;
}

.custom-modal-content .btn-register:hover {
  background-color: #1d4ed8;
  border-color: #1d4ed8;
  color: #ffffff;
}

/* Responsive Adjustments */
@media (max-width: 991.98px) {
  .register-shell {
    max-width: 620px;
  }

  .brand-panel-inner {
    gap: 1.15rem;
    padding: 1.75rem 1.85rem 1.55rem;
  }

  .brand-title {
    font-size: 1.35rem;
    margin-bottom: 0.4rem;
  }

  .brand-text {
    font-size: 0.88rem;
  }

  .form-panel-inner {
    padding: 2rem 1.85rem;
  }
}

@media (max-width: 575.98px) {
  .register-page {
    align-items: flex-start;
  }

  .brand-panel-inner {
    padding: 1.5rem 1.35rem 1.35rem;
  }

  .form-panel-inner {
    padding: 1.75rem 1.35rem 1.55rem;
  }

  .form-header {
    margin-bottom: 1.35rem;
  }

  .page-footnote {
    align-items: flex-start;
    text-align: left !important;
    padding: 0 0.25rem;
  }

  .custom-modal-body {
    padding: 1.85rem 1.25rem 1.4rem;
  }
}
</style>