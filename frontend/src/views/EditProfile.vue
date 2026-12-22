<template>
  <div class="edit-profile-wrapper">
    <main class="edit-profile-page">
      <!-- PAGE HEADER -->
      <header class="page-header">
        <div class="container">
          <div class="col-xl-10 mx-auto">
            <div class="mb-3">
              <router-link to="/user/dashboard" class="back-link">
                <i class="bi bi-arrow-left"></i>
                <span>Back to My Dashboard</span>
              </router-link>
            </div>

            <span class="account-badge mb-2">
              <i class="bi bi-person"></i>
              Account Settings
            </span>
            <h1 class="page-title">Edit Profile</h1>
            <p class="page-subtitle mb-0">
              Update your name, contact details, address, and profile photo
              below.
            </p>
          </div>
        </div>
      </header>

      <!-- MAIN CONTENT -->
      <section class="page-content">
        <div class="container">
          <div class="col-xl-10 mx-auto">
            <div class="row g-4 align-items-start">
              <!-- LEFT: EDIT FORM -->
              <div class="col-lg-8 order-2 order-lg-1">
                <div class="form-card">
                  <form
                    @submit.prevent="updateProfile"
                    enctype="multipart/form-data"
                  >
                    <!-- Section 1: Personal Details -->
                    <div class="form-section">
                      <div class="section-heading-row">
                        <div class="section-icon">
                          <i class="bi bi-person-fill"></i>
                        </div>
                        <div>
                          <h2 class="section-title">Personal Details</h2>
                          <p class="section-desc mb-0">
                            The name and phone number linked to your account.
                          </p>
                        </div>
                      </div>

                      <div class="row g-3">
                        <div class="col-sm-6">
                          <label for="fullName" class="form-label field-label">
                            Full Name <span class="required-mark">*</span>
                          </label>
                          <div class="input-group custom-input-group">
                            <span class="input-group-text">
                              <i class="bi bi-person"></i>
                            </span>
                            <input
                              id="fullName"
                              v-model="fullName"
                              type="text"
                              class="form-control field-input"
                              placeholder="Enter your full name"
                              required
                            />
                          </div>
                        </div>

                        <div class="col-sm-6">
                          <label for="phone" class="form-label field-label">
                            Phone Number <span class="required-mark">*</span>
                          </label>
                          <div class="input-group custom-input-group">
                            <span class="input-group-text">
                              <i class="bi bi-telephone"></i>
                            </span>
                            <input
                              id="phone"
                              v-model="phone"
                              type="tel"
                              class="form-control field-input"
                              placeholder="e.g., 98765 43210"
                              required
                            />
                          </div>
                        </div>
                      </div>
                    </div>

                    <!-- Section 2: Address Details -->
                    <div class="form-section">
                      <div class="section-heading-row">
                        <div class="section-icon">
                          <i class="bi bi-geo-alt"></i>
                        </div>
                        <div>
                          <h2 class="section-title">Address Details</h2>
                          <p class="section-desc mb-0">
                            Keep your address and pin code up to date.
                          </p>
                        </div>
                      </div>

                      <div class="row g-3">
                        <div class="col-sm-8">
                          <label for="address" class="form-label field-label">
                            Address <span class="required-mark">*</span>
                          </label>
                          <div class="input-group custom-input-group">
                            <span class="input-group-text">
                              <i class="bi bi-building"></i>
                            </span>
                            <input
                              id="address"
                              v-model="address"
                              type="text"
                              class="form-control field-input"
                              placeholder="Street, area, and city"
                              required
                            />
                          </div>
                        </div>

                        <div class="col-sm-4">
                          <label for="pinCode" class="form-label field-label">
                            Pin Code <span class="required-mark">*</span>
                          </label>
                          <div class="input-group custom-input-group">
                            <span class="input-group-text">
                              <i class="bi bi-pin-map"></i>
                            </span>
                            <input
                              id="pinCode"
                              v-model="pinCode"
                              type="text"
                              class="form-control field-input"
                              placeholder="e.g., 411001"
                              required
                            />
                          </div>
                        </div>
                      </div>
                    </div>

                    <!-- Section 3: Profile Picture -->
                    <div class="form-section border-0">
                      <div class="section-heading-row">
                        <div class="section-icon">
                          <i class="bi bi-image"></i>
                        </div>
                        <div class="flex-grow-1">
                          <div class="d-flex align-items-center gap-2 flex-wrap">
                            <h2 class="section-title mb-0">Profile Picture</h2>
                            <span class="optional-tag">Optional</span>
                          </div>
                          <p class="section-desc mb-0 mt-1">
                            Add a photo so your account feels personal. You can
                            skip this for now.
                          </p>
                        </div>
                      </div>

                      <div class="upload-box">
                        <label
                          for="profileImage"
                          class="form-label field-label mb-2"
                        >
                          Upload Profile Picture
                        </label>
                        <input
                          id="profileImage"
                          type="file"
                          class="form-control file-input"
                          @change="handleFileUpload"
                          accept="image/*"
                        />
                        <div class="upload-meta mt-2">
                          <span v-if="imageFile" class="file-selected-pill">
                            <i class="bi bi-check-circle-fill"></i>
                            <span>{{ imageFile.name }}</span>
                          </span>
                          <span v-else class="field-hint">
                            JPG, PNG, or WebP images work best.
                          </span>
                        </div>
                      </div>
                    </div>

                    <!-- Action Footer -->
                    <div class="form-actions">
                      <router-link to="/user/dashboard" class="btn btn-cancel">
                        Cancel
                      </router-link>

                      <button type="submit" class="btn btn-primary-custom">
                        <i class="bi bi-check2 me-2"></i>
                        <span>Save Profile</span>
                      </button>
                    </div>
                  </form>
                </div>
              </div>

              <!-- RIGHT: LIVE SUMMARY PREVIEW & TIPS -->
              <div class="col-lg-4 order-1 order-lg-2">
                <div class="sidebar-sticky">
                  <!-- Profile Snapshot Card -->
                  <div class="side-card mb-4">
                    <div class="side-card-header">
                      <span class="side-eyebrow">Profile Preview</span>
                    </div>

                    <div class="preview-card">
                      <div class="preview-banner">
                        <div class="preview-avatar" aria-hidden="true">
                          <span v-if="fullName && fullName.trim()">
                            {{ fullName.trim().charAt(0).toUpperCase() }}
                          </span>
                          <i v-else class="bi bi-person-fill"></i>
                        </div>
                        <div class="preview-heading">
                          <h3 class="preview-name mb-1">
                            {{ fullName || 'Your Name' }}
                          </h3>
                          <span class="preview-photo-status">
                            <i
                              class="bi"
                              :class="
                                imageFile
                                  ? 'bi-file-earmark-image'
                                  : 'bi-person'
                              "
                            ></i>
                            {{
                              imageFile
                                ? 'New photo selected'
                                : 'No new photo selected'
                            }}
                          </span>
                        </div>
                      </div>

                      <div class="preview-details">
                        <div class="preview-row">
                          <i class="bi bi-telephone"></i>
                          <span
                            :class="{
                              'is-placeholder': !phone
                            }"
                          >
                            {{ phone || 'Phone number' }}
                          </span>
                        </div>

                        <div class="preview-row">
                          <i class="bi bi-geo-alt"></i>
                          <span
                            :class="{
                              'is-placeholder': !address
                            }"
                          >
                            {{ address || 'Your address' }}
                          </span>
                        </div>

                        <div class="preview-row mb-0">
                          <i class="bi bi-pin-map"></i>
                          <span
                            :class="{
                              'is-placeholder': !pinCode
                            }"
                          >
                            {{ pinCode || 'Pin code' }}
                          </span>
                        </div>
                      </div>
                    </div>

                    <p class="preview-caption mb-0">
                      A quick look at the details you are saving.
                    </p>
                  </div>

                  <!-- Helpful Tips (desktop) -->
                  <div class="side-card d-none d-lg-block">
                    <div class="d-flex align-items-center gap-2 mb-3">
                      <div class="tip-icon-badge">
                        <i class="bi bi-lightbulb"></i>
                      </div>
                      <h3 class="side-card-title mb-0">Quick tips</h3>
                    </div>

                    <ul class="tips-list list-unstyled mb-0">
                      <li>
                        <i class="bi bi-check-circle-fill"></i>
                        <span>
                          Use a phone number you check often so you never miss
                          booking updates.
                        </span>
                      </li>
                      <li>
                        <i class="bi bi-check-circle-fill"></i>
                        <span>
                          Double-check your address and pin code before clicking
                          save.
                        </span>
                      </li>
                      <li>
                        <i class="bi bi-check-circle-fill"></i>
                        <span>
                          A clear headshot or square photo looks cleanest if you
                          choose to upload one.
                        </span>
                      </li>
                    </ul>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>
    </main>
  </div>
</template>

<script>
import axios from "axios";
import { API_BASE_URL } from '../api';

export default {
  name: "EditProfile",
  data() {
    return {
      fullName: "",
      phone: "",
      address: "",
      pinCode: "",
      imageFile: null
    };
  },
  methods: {
    handleFileUpload(event) {
      this.imageFile = event.target.files[0];
    },
    async updateProfile() {
      const formData = new FormData();
      formData.append("full_name", this.fullName);
      formData.append("phone", this.phone);
      formData.append("address", this.address);
      formData.append("pin_code", this.pinCode);
      if (this.imageFile) {
        formData.append("profile_image", this.imageFile);
      }

      try {
        const res = await axios.put(`${API_BASE_URL}/user/profile`, formData);
        alert(res.data.message || "Profile updated successfully");
        this.$router.push("/user/dashboard");
      } catch (err) {
        alert(err.response?.data.message || "Failed to update profile");
      }
    }
  }
};
</script>

<style scoped>
/* Shell & Shared Design Tokens */
.edit-profile-wrapper {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f8fafc;
}

.edit-profile-page {
  --brand-navy: #172554;
  --brand-blue: #2563eb;
  --brand-blue-hover: #1d4ed8;
  --brand-blue-soft: #eff6ff;
  --bg-page: #f8fafc;
  --bg-card: #ffffff;
  --text-primary: #1e293b;
  --text-secondary: #64748b;
  --border-subtle: #e2e8f0;
  --success: #16a34a;
  --success-soft: #f0fdf4;
  --success-border: #bbf7d0;
  --danger: #dc2626;
  --radius-card: 16px;
  --radius-input: 10px;
  --radius-btn: 10px;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 14px rgba(15, 23, 42, 0.04);

  flex: 1;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  color: var(--text-primary);
  background-color: var(--bg-page);
  overflow-x: hidden;
}

/* Header Band */
.page-header {
  background-color: var(--bg-card);
  border-bottom: 1px solid var(--border-subtle);
  padding: 2rem 0 2.25rem;
}

.back-link {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.9rem;
  font-weight: 500;
  color: var(--text-secondary);
  text-decoration: none;
  transition: color 0.15s ease;
}

.back-link:hover {
  color: var(--brand-blue);
}

.account-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  padding: 0.3rem 0.75rem;
  border-radius: 999px;
}

.page-title {
  font-size: clamp(1.55rem, 2.6vw, 2rem);
  font-weight: 700;
  line-height: 1.25;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  margin-bottom: 0.35rem;
}

.page-subtitle {
  font-size: 0.96rem;
  line-height: 1.55;
  color: var(--text-secondary);
  max-width: 560px;
}

/* Main Content */
.page-content {
  padding: 2.25rem 0 4rem;
}

/* Form Card & Sections */
.form-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.form-section {
  padding: 1.85rem 2rem;
  border-bottom: 1px solid var(--border-subtle);
}

.section-heading-row {
  display: flex;
  align-items: flex-start;
  gap: 0.9rem;
  margin-bottom: 1.4rem;
}

.section-icon {
  flex-shrink: 0;
  width: 38px;
  height: 38px;
  border-radius: 10px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.05rem;
}

.section-title {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--brand-navy);
  margin-bottom: 0.2rem;
}

.section-desc {
  font-size: 0.88rem;
  color: var(--text-secondary);
  line-height: 1.45;
}

.optional-tag {
  font-size: 0.72rem;
  font-weight: 600;
  color: var(--text-secondary);
  background-color: #f1f5f9;
  padding: 0.2rem 0.55rem;
  border-radius: 999px;
}

/* Inputs & Input Groups */
.field-label {
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 0.45rem;
}

.required-mark {
  color: var(--danger);
}

.field-input {
  min-height: 44px;
  font-size: 0.94rem;
  color: var(--text-primary);
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: var(--radius-input);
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
  padding: 0.5rem 0.85rem;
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

/* File Upload Box */
.upload-box {
  background-color: #f8fafc;
  border: 1.5px dashed #cbd5e1;
  border-radius: 12px;
  padding: 1.15rem 1.25rem;
  transition: border-color 0.15s ease, background-color 0.15s ease;
}

.upload-box:focus-within {
  border-color: var(--brand-blue);
  background-color: #f8fbff;
}

.file-input {
  font-size: 0.88rem;
  color: #475569;
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: var(--radius-input);
  padding: 0.4rem 0.5rem;
}

.file-input:focus {
  border-color: var(--brand-blue);
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
  outline: none;
}

.file-input::file-selector-button {
  font-size: 0.84rem;
  font-weight: 600;
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  border: 1px solid #bfdbfe;
  border-radius: 8px;
  padding: 0.35rem 0.85rem;
  margin-right: 0.75rem;
  cursor: pointer;
  transition: background-color 0.15s ease, color 0.15s ease,
    border-color 0.15s ease;
}

.file-input::file-selector-button:hover {
  background-color: var(--brand-blue);
  border-color: var(--brand-blue);
  color: #ffffff;
}

.upload-meta {
  min-height: 22px;
}

.field-hint {
  font-size: 0.82rem;
  color: var(--text-secondary);
}

.file-selected-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.82rem;
  font-weight: 600;
  color: #15803d;
  background-color: var(--success-soft);
  border: 1px solid var(--success-border);
  padding: 0.25rem 0.7rem;
  border-radius: 999px;
  word-break: break-all;
}

.file-selected-pill i {
  color: var(--success);
  flex-shrink: 0;
}

/* Action Footer */
.form-actions {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 0.75rem;
  padding: 1.25rem 2rem;
  background-color: #f8fafc;
  border-top: 1px solid var(--border-subtle);
}

.btn-cancel {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  padding: 0.6rem 1.35rem;
  font-size: 0.92rem;
  font-weight: 600;
  color: #475569;
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: var(--radius-btn);
  text-decoration: none;
  transition: background-color 0.15s ease, color 0.15s ease,
    border-color 0.15s ease;
}

.btn-cancel:hover {
  background-color: #f1f5f9;
  color: var(--text-primary);
  border-color: #94a3b8;
}

.btn-primary-custom {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  padding: 0.6rem 1.65rem;
  font-size: 0.92rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
  transition: background-color 0.15s ease, border-color 0.15s ease,
    box-shadow 0.15s ease;
}

.btn-primary-custom:hover {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 10px rgba(37, 99, 235, 0.28);
}

/* Right Sidebar */
.sidebar-sticky {
  position: sticky;
  top: 1.5rem;
}

.side-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.35rem;
  box-shadow: var(--shadow-sm);
}

.side-card-header {
  margin-bottom: 0.9rem;
}

.side-eyebrow {
  font-size: 0.75rem;
  font-weight: 700;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--text-secondary);
}

/* Preview Card */
.preview-card {
  border: 1px solid var(--border-subtle);
  border-radius: 12px;
  overflow: hidden;
  background-color: #ffffff;
  margin-bottom: 0.75rem;
}

.preview-banner {
  display: flex;
  align-items: center;
  gap: 0.9rem;
  padding: 1.15rem 1.1rem;
  background:
    radial-gradient(circle at 90% 15%, rgba(37, 99, 235, 0.45), transparent 58%),
    linear-gradient(135deg, #172554 0%, #1e3a8a 100%);
}

.preview-avatar {
  flex-shrink: 0;
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background-color: rgba(255, 255, 255, 0.16);
  border: 1.5px solid rgba(255, 255, 255, 0.3);
  color: #ffffff;
  font-size: 1.25rem;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
}

.preview-heading {
  min-width: 0;
}

.preview-name {
  font-size: 1rem;
  font-weight: 700;
  color: #ffffff;
  line-height: 1.3;
  word-break: break-word;
}

.preview-photo-status {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.76rem;
  color: #dbeafe;
}

.preview-details {
  padding: 1rem 1.1rem;
}

.preview-row {
  display: flex;
  align-items: flex-start;
  gap: 0.6rem;
  font-size: 0.86rem;
  line-height: 1.45;
  color: var(--text-primary);
  margin-bottom: 0.65rem;
  word-break: break-word;
}

.preview-row i {
  color: var(--brand-blue);
  margin-top: 0.15rem;
  flex-shrink: 0;
}

.preview-row .is-placeholder {
  color: #94a3b8;
}

.preview-caption {
  font-size: 0.8rem;
  color: var(--text-secondary);
}

/* Tips Card */
.tip-icon-badge {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 0.95rem;
}

.side-card-title {
  font-size: 0.95rem;
  font-weight: 600;
  color: var(--brand-navy);
}

.tips-list {
  display: flex;
  flex-direction: column;
  gap: 0.75rem;
}

.tips-list li {
  display: flex;
  align-items: flex-start;
  gap: 0.6rem;
  font-size: 0.86rem;
  line-height: 1.5;
  color: #475569;
}

.tips-list i {
  color: var(--success);
  font-size: 0.85rem;
  margin-top: 0.22rem;
  flex-shrink: 0;
}

/* Responsive Adjustments */
@media (max-width: 991.98px) {
  .sidebar-sticky {
    position: static;
  }

  .side-card.mb-4 {
    margin-bottom: 0 !important;
  }

  .page-content {
    padding: 1.75rem 0 3rem;
  }
}

@media (max-width: 575.98px) {
  .page-header {
    padding: 1.5rem 0 1.75rem;
  }

  .form-section {
    padding: 1.35rem 1.25rem;
  }

  .upload-box {
    padding: 1rem;
  }

  .form-actions {
    flex-direction: column-reverse;
    align-items: stretch;
    padding: 1.15rem 1.25rem;
  }

  .btn-cancel,
  .btn-primary-custom {
    width: 100%;
  }
}
</style>