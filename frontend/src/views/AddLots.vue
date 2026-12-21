<template>
  <div class="manage-lot-wrapper">
    <Navbar />

    <main class="manage-lot-page">
      <!-- PAGE HEADER -->
      <header class="page-header">
        <div class="container">
          <div class="mb-3">
            <router-link to="/admin/dashboard" class="back-link">
              <i class="bi bi-arrow-left"></i>
              <span>Back to Admin Dashboard</span>
            </router-link>
          </div>

          <div class="d-flex flex-wrap align-items-center gap-2 mb-2">
            <span
              class="mode-badge"
              :class="isEditMode ? 'mode-badge-edit' : 'mode-badge-create'"
            >
              <i
                class="bi"
                :class="isEditMode ? 'bi-pencil-square' : 'bi-plus-circle'"
              ></i>
              {{ isEditMode ? 'Editing existing lot' : 'New listing' }}
            </span>
          </div>

          <h1 class="page-title">
            {{ isEditMode ? 'Update Parking Lot Details' : 'Add a New Parking Lot' }}
          </h1>
          <p class="page-subtitle mb-0">
            {{
              isEditMode
                ? 'Change the details below and save your updates when you are ready.'
                : 'Fill in the details below to add a parking location to your dashboard.'
            }}
          </p>
        </div>
      </header>

      <!-- MAIN CONTENT -->
      <section class="page-content">
        <div class="container">
          <!-- ERROR ALERT -->
          <div
            v-if="errorMessage"
            class="alert-banner alert-banner-danger mb-4"
            role="alert"
          >
            <i class="bi bi-exclamation-triangle-fill"></i>
            <div>
              <strong class="alert-title">Something went wrong</strong>
              <p class="alert-text mb-0">{{ errorMessage }}</p>
            </div>
          </div>

          <!-- LOADING STATE -->
          <div v-if="isLoading" class="state-card text-center">
            <div class="spinner-border state-spinner mb-3" role="status">
              <span class="visually-hidden">Loading...</span>
            </div>
            <h2 class="state-title">Loading lot details...</h2>
            <p class="state-text mb-0">
              Please wait a moment while we fetch the latest information.
            </p>
          </div>

          <!-- FORM + SIDEBAR -->
          <div v-if="!isLoading" class="row g-4 align-items-start">
            <!-- LEFT: MAIN FORM -->
            <div class="col-lg-8">
              <div class="form-card">
                <form @submit.prevent="handleSubmit">
                  <!-- Section 1: Basic Details -->
                  <div class="form-section">
                    <div class="section-heading-row">
                      <div class="section-icon">
                        <i class="bi bi-building"></i>
                      </div>
                      <div>
                        <h2 class="section-title">Basic Details</h2>
                        <p class="section-desc mb-0">
                          Give this parking lot a clear name and full location.
                        </p>
                      </div>
                    </div>

                    <div class="mb-3">
                      <label for="lotName" class="form-label field-label">
                        Lot Name <span class="required-mark">*</span>
                      </label>
                      <input
                        type="text"
                        class="form-control field-input"
                        id="lotName"
                        v-model="lotForm.lot_name"
                        placeholder="e.g., Airport T1 Parking"
                        required
                      />
                    </div>

                    <div class="mb-3">
                      <label for="lotAddress" class="form-label field-label">
                        Address <span class="required-mark">*</span>
                      </label>
                      <textarea
                        class="form-control field-input field-textarea"
                        id="lotAddress"
                        v-model="lotForm.address"
                        rows="3"
                        placeholder="Enter street name, landmark, and area"
                        required
                      ></textarea>
                    </div>

                    <div class="row g-3">
                      <div class="col-sm-6">
                        <label for="lotPincode" class="form-label field-label">
                          Pin Code <span class="required-mark">*</span>
                        </label>
                        <div class="input-group custom-input-group">
                          <span class="input-group-text">
                            <i class="bi bi-geo-alt"></i>
                          </span>
                          <input
                            type="text"
                            class="form-control field-input"
                            id="lotPincode"
                            v-model="lotForm.pincode"
                            placeholder="e.g., 411001"
                            required
                          />
                        </div>
                      </div>
                    </div>
                  </div>

                  <!-- Section 2: Pricing & Capacity -->
                  <div class="form-section">
                    <div class="section-heading-row">
                      <div class="section-icon">
                        <i class="bi bi-layers"></i>
                      </div>
                      <div>
                        <h2 class="section-title">Pricing &amp; Capacity</h2>
                        <p class="section-desc mb-0">
                          Set the hourly rate and total number of parking spots.
                        </p>
                      </div>
                    </div>

                    <div class="row g-3">
                      <div class="col-sm-6">
                        <label for="lotPrice" class="form-label field-label">
                          Price per Hour (₹) <span class="required-mark">*</span>
                        </label>
                        <div class="input-group custom-input-group">
                          <span class="input-group-text fw-semibold">₹</span>
                          <input
                            type="number"
                            class="form-control field-input"
                            id="lotPrice"
                            v-model.number="lotForm.price_per_hour"
                            min="0"
                            placeholder="e.g., 40"
                            required
                          />
                          <span class="input-group-text suffix-text">/ hr</span>
                        </div>
                      </div>

                      <div class="col-sm-6">
                        <label for="lotSpots" class="form-label field-label">
                          Total Number of Spots <span class="required-mark">*</span>
                        </label>
                        <div class="input-group custom-input-group">
                          <span class="input-group-text">
                            <i class="bi bi-grid-3x3-gap"></i>
                          </span>
                          <input
                            type="number"
                            class="form-control field-input"
                            id="lotSpots"
                            v-model.number="lotForm.total_spots"
                            min="1"
                            placeholder="e.g., 100"
                            required
                          />
                          <span class="input-group-text suffix-text">spots</span>
                        </div>
                      </div>
                    </div>

                    <div v-if="isEditMode" class="info-note mt-3">
                      <i class="bi bi-info-circle-fill"></i>
                      <span>
                        You can increase the spot count anytime. To reduce it,
                        make sure the extra spots are currently available.
                      </span>
                    </div>
                  </div>

                  <!-- Section 3: Lot Image -->
                  <div class="form-section border-0">
                    <div class="section-heading-row">
                      <div class="section-icon">
                        <i class="bi bi-image"></i>
                      </div>
                      <div class="flex-grow-1">
                        <div class="d-flex align-items-center gap-2 flex-wrap">
                          <h2 class="section-title mb-0">Cover Image</h2>
                          <span class="optional-tag">Optional</span>
                        </div>
                        <p class="section-desc mb-0 mt-1">
                          Add a direct photo link so drivers can recognize this
                          location.
                        </p>
                      </div>
                    </div>

                    <div>
                      <label for="lotImageUrl" class="form-label field-label">
                        Lot Image URL
                      </label>
                      <div class="input-group custom-input-group">
                        <span class="input-group-text">
                          <i class="bi bi-link-45deg"></i>
                        </span>
                        <input
                          type="url"
                          class="form-control field-input"
                          id="lotImageUrl"
                          v-model="lotForm.image_url"
                          placeholder="https://example.com/parking-lot.jpg"
                        />
                      </div>
                      <small class="field-hint d-block mt-2">
                        Paste a direct image link ending in .jpg, .png, or
                        .webp. You can leave this blank for now.
                      </small>
                    </div>
                  </div>

                  <!-- Action Footer -->
                  <div class="form-actions">
                    <router-link
                      to="/admin/dashboard"
                      class="btn btn-cancel"
                    >
                      Cancel
                    </router-link>

                    <button
                      type="submit"
                      class="btn btn-submit"
                      :disabled="isSubmitting"
                    >
                      <span
                        v-if="isSubmitting"
                        class="spinner-border spinner-border-sm me-2"
                        role="status"
                        aria-hidden="true"
                      ></span>
                      <i
                        v-else
                        class="bi me-2"
                        :class="isEditMode ? 'bi-check2' : 'bi-plus-lg'"
                      ></i>
                      {{
                        isSubmitting
                          ? 'Saving...'
                          : isEditMode
                            ? 'Save Changes'
                            : 'Create Parking Lot'
                      }}
                    </button>
                  </div>
                </form>
              </div>
            </div>

            <!-- RIGHT: SUMMARY PREVIEW & TIPS -->
            <div class="col-lg-4">
              <div class="sidebar-sticky">
                <!-- Snapshot Preview (bound to existing lotForm, zero broken image risk) -->
                <div class="side-card mb-4">
                  <div class="side-card-header">
                    <span class="side-eyebrow">Quick Preview</span>
                  </div>

                  <div class="preview-tile">
                    <div class="preview-banner">
                      <div class="preview-p-badge">P</div>
                      <span class="preview-price-pill">
                        {{
                          lotForm.price_per_hour !== null &&
                          lotForm.price_per_hour !== ''
                            ? '₹' + lotForm.price_per_hour + ' / hr'
                            : 'Rate / hr'
                        }}
                      </span>
                    </div>

                    <div class="preview-body">
                      <h3 class="preview-title">
                        {{ lotForm.lot_name || 'Parking lot name' }}
                      </h3>
                      <p class="preview-address">
                        <i class="bi bi-geo-alt"></i>
                        <span>
                          {{ lotForm.address || 'Full address will show here' }}
                        </span>
                      </p>

                      <div class="preview-meta">
                        <span class="meta-chip">
                          <i class="bi bi-pin-map"></i>
                          {{ lotForm.pincode || 'Pin code' }}
                        </span>
                        <span class="meta-chip meta-chip-spots">
                          <i class="bi bi-grid-3x3-gap"></i>
                          {{
                            lotForm.total_spots
                              ? lotForm.total_spots + ' spots'
                              : 'Spot count'
                          }}
                        </span>
                      </div>
                    </div>
                  </div>

                  <p class="preview-caption mb-0">
                    A quick snapshot of the details entered so far.
                  </p>
                </div>

                <!-- Helpful Tips -->
                <div class="side-card">
                  <div class="d-flex align-items-center gap-2 mb-3">
                    <div class="tip-icon-badge">
                      <i class="bi bi-lightbulb"></i>
                    </div>
                    <h3 class="side-card-title mb-0">Before you save</h3>
                  </div>

                  <ul class="tips-list list-unstyled mb-0">
                    <li>
                      <i class="bi bi-check-circle-fill"></i>
                      <span>
                        Use a familiar name or landmark so drivers find it
                        quickly.
                      </span>
                    </li>
                    <li>
                      <i class="bi bi-check-circle-fill"></i>
                      <span>
                        Double-check the pin code and hourly rate to avoid
                        confusion later.
                      </span>
                    </li>
                    <li>
                      <i class="bi bi-check-circle-fill"></i>
                      <span>
                        Make sure your image link opens the photo directly in a
                        browser tab.
                      </span>
                    </li>
                  </ul>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>
    </main>

    <Footer />
  </div>
</template>

<script>
import Navbar from '../components/Navbar.vue';
import Footer from '../components/Footer.vue';
import axios from 'axios';

const API_BASE_URL = 'http://127.0.0.1:5000';

export default {
  name: 'ManageLotPage',
  components: {
    Navbar,
    Footer
  },
  data() {
    return {
      lotForm: {
        id: null,
        lot_name: '',
        address: '',
        pincode: '',
        price_per_hour: null,
        total_spots: null,
        image_url: '', 
      },
      isEditMode: false,
      isLoading: false,
      isSubmitting: false,
      errorMessage: '',
    };
  },
  methods: {
    getAuthHeaders() {
      const token = localStorage.getItem('authToken');
      return token ? {
        'Authorization': `Bearer ${token}`,
        'Content-Type': 'application/json'
      } : {};
    },
    async fetchLotData(lotId) {
      this.isLoading = true;
      this.errorMessage = '';
      try {
        const response = await axios.get(`${API_BASE_URL}/admin/parking_lots/${lotId}`, {
          headers: this.getAuthHeaders()
        });
        const lotData = response.data;
        this.lotForm.id = lotData.id;
        this.lotForm.lot_name = lotData.lot_name;
        this.lotForm.address = lotData.address;
        this.lotForm.pincode = lotData.pincode;
        this.lotForm.price_per_hour = lotData.price_per_hour;
        this.lotForm.total_spots = lotData.total_spots;
        this.lotForm.image_url = lotData.image_name || ''; 
      } catch (error) {
        console.error("Failed to fetch lot data:", error);
        this.errorMessage = "Could not load lot details. Please go back and try again.";
      } finally {
        this.isLoading = false;
      }
    },
    async handleSubmit() {
      this.isSubmitting = true;
      this.errorMessage = '';

      const payload = {
        lot_name: this.lotForm.lot_name,
        address: this.lotForm.address,
        pincode: this.lotForm.pincode,
        price_per_hour: this.lotForm.price_per_hour,
        total_spots: this.lotForm.total_spots,
        image_url: this.lotForm.image_url, 
      };
      
      try {
        if (this.isEditMode) {
          // --- UPDATE LOT ---
          await axios.put(`${API_BASE_URL}/admin/update_lots/${this.lotForm.id}`, payload, {
            headers: this.getAuthHeaders()
          });
          alert(`Parking lot "${this.lotForm.lot_name}" has been updated!`);
        } else {
          // --- CREATE LOT ---
          await axios.post(`${API_BASE_URL}/admin/create_lots`, payload, {
            headers: this.getAuthHeaders()
          });
          alert(`New parking lot "${this.lotForm.lot_name}" has been created!`);
        }
        this.$router.push('/admin/dashboard');
      } catch (error) {
        console.error("Form submission failed:", error);
        this.errorMessage = (error.response && error.response.data && error.response.data.msg) 
                            ? error.response.data.msg 
                            : "An error occurred. Please check the details and try again.";
      } finally {
        this.isSubmitting = false;
      }
    }
  },
  created() {
    const lotId = this.$route.params.id;
    if (lotId) {
      this.isEditMode = true;
      this.fetchLotData(lotId); 
    }
  }
};
</script>

<style scoped>
/* Page Layout & Shared Tokens */
.manage-lot-wrapper {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: #f8fafc;
}

.manage-lot-page {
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
  --danger: #dc2626;
  --danger-soft: #fef2f2;
  --danger-border: #fecaca;
  --radius-card: 16px;
  --radius-input: 10px;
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

.mode-badge {
  display: inline-flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.78rem;
  font-weight: 600;
  padding: 0.3rem 0.75rem;
  border-radius: 999px;
}

.mode-badge-create {
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
}

.mode-badge-edit {
  background-color: #eef2ff;
  color: var(--brand-navy);
}

.page-title {
  font-size: clamp(1.5rem, 2.6vw, 2rem);
  font-weight: 700;
  line-height: 1.25;
  letter-spacing: -0.02em;
  color: var(--brand-navy);
  margin-bottom: 0.45rem;
}

.page-subtitle {
  font-size: 0.98rem;
  line-height: 1.55;
  color: var(--text-secondary);
  max-width: 620px;
}

/* Main Content */
.page-content {
  padding: 2.25rem 0 4rem;
}

/* Error Banner */
.alert-banner {
  display: flex;
  align-items: flex-start;
  gap: 0.85rem;
  padding: 1rem 1.25rem;
  border-radius: 12px;
  border: 1px solid transparent;
}

.alert-banner-danger {
  background-color: var(--danger-soft);
  border-color: var(--danger-border);
  color: #991b1b;
}

.alert-banner-danger i {
  font-size: 1.15rem;
  color: var(--danger);
  margin-top: 0.1rem;
  flex-shrink: 0;
}

.alert-title {
  display: block;
  font-size: 0.92rem;
  font-weight: 600;
  margin-bottom: 0.15rem;
}

.alert-text {
  font-size: 0.9rem;
  line-height: 1.5;
}

/* Loading State Card */
.state-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 4rem 2rem;
  box-shadow: var(--shadow-sm);
}

.state-spinner {
  width: 2.25rem;
  height: 2.25rem;
  color: var(--brand-blue);
}

.state-title {
  font-size: 1.1rem;
  font-weight: 600;
  color: var(--brand-navy);
  margin-bottom: 0.35rem;
}

.state-text {
  font-size: 0.92rem;
  color: var(--text-secondary);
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
  font-weight: 600;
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

/* Inputs & Labels */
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

.field-textarea {
  min-height: 98px;
  resize: vertical;
  line-height: 1.55;
}

.custom-input-group .input-group-text {
  background-color: #f8fafc;
  border: 1px solid #cbd5e1;
  color: var(--text-secondary);
  font-size: 0.9rem;
  border-radius: var(--radius-input);
  padding: 0.5rem 0.85rem;
}

.custom-input-group .suffix-text {
  font-size: 0.85rem;
  font-weight: 500;
}

.custom-input-group:focus-within .input-group-text {
  border-color: var(--brand-blue);
}

.custom-input-group .field-input:focus {
  position: relative;
  z-index: 2;
}

.field-hint {
  font-size: 0.82rem;
  color: var(--text-secondary);
  line-height: 1.45;
}

.info-note {
  display: flex;
  align-items: flex-start;
  gap: 0.65rem;
  background-color: var(--brand-blue-soft);
  border: 1px solid #bfdbfe;
  color: #1e40af;
  border-radius: 10px;
  padding: 0.75rem 0.95rem;
  font-size: 0.85rem;
  line-height: 1.5;
}

.info-note i {
  color: var(--brand-blue);
  margin-top: 0.15rem;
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
  border-radius: var(--radius-input);
  text-decoration: none;
  transition: background-color 0.15s ease, color 0.15s ease, border-color 0.15s ease;
}

.btn-cancel:hover {
  background-color: #f1f5f9;
  color: var(--text-primary);
  border-color: #94a3b8;
}

.btn-submit {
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
  border-radius: var(--radius-input);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
  transition: background-color 0.15s ease, border-color 0.15s ease, box-shadow 0.15s ease;
}

.btn-submit:hover:not(:disabled) {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 10px rgba(37, 99, 235, 0.28);
}

.btn-submit:disabled {
  background-color: #93c5fd;
  border-color: #93c5fd;
  color: #ffffff;
  cursor: not-allowed;
  box-shadow: none;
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

/* Preview Tile */
.preview-tile {
  border: 1px solid var(--border-subtle);
  border-radius: 12px;
  overflow: hidden;
  background-color: #ffffff;
  margin-bottom: 0.75rem;
}

.preview-banner {
  position: relative;
  height: 112px;
  padding: 0.9rem;
  background:
    radial-gradient(circle at 85% 20%, rgba(37, 99, 235, 0.45), transparent 55%),
    linear-gradient(135deg, #172554 0%, #1e3a8a 100%);
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
}

.preview-p-badge {
  width: 38px;
  height: 38px;
  border-radius: 10px;
  background-color: rgba(255, 255, 255, 0.14);
  border: 1px solid rgba(255, 255, 255, 0.25);
  color: #ffffff;
  font-weight: 700;
  font-size: 1.1rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.preview-price-pill {
  background-color: rgba(255, 255, 255, 0.95);
  color: var(--brand-navy);
  font-size: 0.78rem;
  font-weight: 700;
  padding: 0.3rem 0.65rem;
  border-radius: 999px;
  box-shadow: 0 2px 6px rgba(15, 23, 42, 0.18);
}

.preview-body {
  padding: 1rem;
}

.preview-title {
  font-size: 1rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 0.35rem;
  word-break: break-word;
}

.preview-address {
  display: flex;
  align-items: flex-start;
  gap: 0.4rem;
  font-size: 0.84rem;
  line-height: 1.45;
  color: var(--text-secondary);
  margin-bottom: 0.85rem;
  word-break: break-word;
}

.preview-address i {
  color: var(--brand-blue);
  margin-top: 0.15rem;
  flex-shrink: 0;
}

.preview-meta {
  display: flex;
  flex-wrap: wrap;
  gap: 0.5rem;
  padding-top: 0.75rem;
  border-top: 1px solid #f1f5f9;
}

.meta-chip {
  display: inline-flex;
  align-items: center;
  gap: 0.35rem;
  font-size: 0.78rem;
  font-weight: 500;
  color: #475569;
  background-color: #f8fafc;
  border: 1px solid var(--border-subtle);
  padding: 0.25rem 0.6rem;
  border-radius: 8px;
}

.meta-chip-spots {
  color: #15803d;
  background-color: #f0fdf4;
  border-color: #bbf7d0;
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

  .form-actions {
    flex-direction: column-reverse;
    align-items: stretch;
    padding: 1.15rem 1.25rem;
  }

  .btn-cancel,
  .btn-submit {
    width: 100%;
  }
}
</style>