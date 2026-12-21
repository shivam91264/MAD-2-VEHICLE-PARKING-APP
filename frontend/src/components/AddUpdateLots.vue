<template>
  <div class="manage-lot-page-wrapper">
    <Navbar />

    <main class="manage-lot-page">
      <!-- PAGE HEADER -->
      <header class="page-header">
        <div class="container">
          <div class="mb-3">
            <router-link to="/admin/dashboard" class="back-link">
              <i class="bi bi-arrow-left" aria-hidden="true"></i>
              <span>Back to Admin Dashboard</span>
            </router-link>
          </div>

          <div class="header-flex">
            <div>
              <span class="eyebrow-badge mb-2">
                <i
                  class="bi"
                  :class="isEditMode ? 'bi-pencil-square' : 'bi-plus-circle'"
                  aria-hidden="true"
                ></i>
                Admin
              </span>
              <h1 class="page-title">
                {{
                  isEditMode
                    ? 'Update Parking Lot Details'
                    : 'Add a New Parking Lot'
                }}
              </h1>
              <p class="page-subtitle mb-0">
                {{
                  isEditMode
                    ? 'Update the name, address, hourly rate, or spot count for this lot.'
                    : 'Enter the lot location, hourly rate, and spot count to make it available to drivers.'
                }}
              </p>
            </div>

            <div class="mode-chip" :class="isEditMode ? 'chip-edit' : 'chip-new'">
              <i
                class="bi"
                :class="isEditMode ? 'bi-pencil' : 'bi-p-square-fill'"
                aria-hidden="true"
              ></i>
              <span>
                {{
                  isEditMode
                    ? lotForm.id
                      ? `Editing Lot #${lotForm.id}`
                      : 'Edit Mode'
                    : 'New Listing'
                }}
              </span>
            </div>
          </div>
        </div>
      </header>

      <!-- MAIN CONTENT -->
      <section class="page-content">
        <div class="container">
          <div class="row g-4 align-items-start">
            <!-- LEFT: FORM CARD -->
            <div class="col-lg-8">
              <!-- Error Banner (shown whether loading or loaded) -->
              <div
                v-if="errorMessage"
                class="alert-banner alert-banner-danger mb-4"
                role="alert"
              >
                <i
                  class="bi bi-exclamation-triangle-fill"
                  aria-hidden="true"
                ></i>
                <div>
                  <strong class="d-block mb-1">Something went wrong</strong>
                  <span>{{ errorMessage }}</span>
                </div>
              </div>

              <!-- Loading State Card -->
              <div v-if="isLoading" class="form-card state-card text-center">
                <div class="spinner-border state-spinner mb-3" role="status">
                  <span class="visually-hidden">Loading...</span>
                </div>
                <h2 class="state-title">Loading lot details...</h2>
                <p class="state-text mx-auto mb-0">
                  Please wait while we fetch the current details for this
                  parking lot.
                </p>
              </div>

              <!-- Main Form Card -->
              <div v-else class="form-card">
                <form @submit.prevent="handleSubmit">
                  <!-- Section 1: Basic Details -->
                  <div class="form-section">
                    <div class="section-heading-row">
                      <div class="section-icon" aria-hidden="true">
                        <i class="bi bi-building"></i>
                      </div>
                      <div>
                        <h2 class="section-title">Basic details</h2>
                        <p class="section-desc mb-0">
                          Give this parking lot a clear name and address so
                          drivers can find it easily.
                        </p>
                      </div>
                    </div>

                    <div class="mb-3">
                      <label for="lotName" class="form-label field-label">
                        Lot Name <span class="required-mark">*</span>
                      </label>
                      <div class="input-group custom-input-group">
                        <span class="input-group-text" aria-hidden="true">
                          <i class="bi bi-p-square"></i>
                        </span>
                        <input
                          type="text"
                          class="form-control field-input"
                          id="lotName"
                          v-model="lotForm.lot_name"
                          placeholder="e.g., Airport T1 Parking"
                          required
                        />
                      </div>
                    </div>

                    <div class="mb-3">
                      <label for="lotAddress" class="form-label field-label">
                        Address <span class="required-mark">*</span>
                      </label>
                      <div
                        class="input-group custom-input-group textarea-input-group"
                      >
                        <span
                          class="input-group-text textarea-addon"
                          aria-hidden="true"
                        >
                          <i class="bi bi-geo-alt"></i>
                        </span>
                        <textarea
                          class="form-control field-input field-textarea"
                          id="lotAddress"
                          v-model="lotForm.address"
                          rows="3"
                          placeholder="Enter full address"
                          required
                        ></textarea>
                      </div>
                    </div>

                    <div class="row g-3">
                      <div class="col-sm-6">
                        <label for="lotPincode" class="form-label field-label">
                          Pin Code <span class="required-mark">*</span>
                        </label>
                        <div class="input-group custom-input-group">
                          <span class="input-group-text" aria-hidden="true">
                            <i class="bi bi-pin-map"></i>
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
                        <span class="field-hint d-block mt-1">
                          Used when drivers search by area code.
                        </span>
                      </div>
                    </div>
                  </div>

                  <!-- Section 2: Pricing & Capacity -->
                  <div class="form-section">
                    <div class="section-heading-row">
                      <div class="section-icon" aria-hidden="true">
                        <i class="bi bi-currency-rupee"></i>
                      </div>
                      <div>
                        <h2 class="section-title">Pricing &amp; capacity</h2>
                        <p class="section-desc mb-0">
                          Set the hourly rate and total number of parking spots
                          at this location.
                        </p>
                      </div>
                    </div>

                    <div class="row g-3">
                      <div class="col-sm-6">
                        <label for="lotPrice" class="form-label field-label">
                          Price per Hour (₹) <span class="required-mark">*</span>
                        </label>
                        <div class="input-group custom-input-group">
                          <span
                            class="input-group-text fw-semibold"
                            aria-hidden="true"
                          >
                            ₹
                          </span>
                          <input
                            type="number"
                            class="form-control field-input num-input"
                            id="lotPrice"
                            v-model.number="lotForm.price_per_hour"
                            min="0"
                            placeholder="e.g., 80"
                            required
                          />
                        </div>
                        <span class="field-hint d-block mt-1">
                          Base hourly charge before any plan discounts.
                        </span>
                      </div>

                      <div class="col-sm-6">
                        <label for="lotSpots" class="form-label field-label">
                          Total Number of Spots
                          <span class="required-mark">*</span>
                        </label>
                        <div class="input-group custom-input-group">
                          <span class="input-group-text" aria-hidden="true">
                            <i class="bi bi-car-front"></i>
                          </span>
                          <input
                            type="number"
                            class="form-control field-input num-input"
                            id="lotSpots"
                            v-model.number="lotForm.total_spots"
                            min="1"
                            placeholder="e.g., 100"
                            required
                          />
                        </div>
                        <span class="field-hint d-block mt-1">
                          Maximum vehicles this lot can hold at once.
                        </span>
                      </div>
                    </div>

                    <!-- Edit Mode Spot Count Hint -->
                    <div
                      v-if="isEditMode"
                      class="inline-note note-info mt-3"
                    >
                      <i class="bi bi-info-circle-fill" aria-hidden="true"></i>
                      <span>
                        Note: You can only increase spots freely. To decrease
                        them, make sure all extra spots are available first.
                      </span>
                    </div>
                  </div>

                  <!-- Section 3: Lot Image -->
                  <div class="form-section border-0">
                    <div class="section-heading-row">
                      <div class="section-icon icon-slate" aria-hidden="true">
                        <i class="bi bi-image"></i>
                      </div>
                      <div>
                        <h2 class="section-title">Lot image</h2>
                        <p class="section-desc mb-0">
                          Optional photo reference for this parking lot.
                        </p>
                      </div>
                    </div>

                    <div class="upload-box">
                      <div class="upload-box-header">
                        <div class="upload-icon" aria-hidden="true">
                          <i class="bi bi-cloud-arrow-up"></i>
                        </div>
                        <div class="min-w-0">
                          <label for="lotImage" class="upload-label mb-0">
                            Lot Image
                          </label>
                          <p class="upload-subtext mb-0">
                            Choose a JPG, PNG, or WebP image from your device.
                          </p>
                        </div>
                      </div>

                      <input
                        type="file"
                        class="form-control file-input mt-3"
                        id="lotImage"
                        @change="handleImageUpload"
                        accept="image/*"
                      />

                      <div
                        v-if="lotForm.imageName"
                        class="file-status-pill mt-3"
                        :class="
                          lotForm.imageName === 'No image uploaded'
                            ? 'status-muted'
                            : 'status-selected'
                        "
                      >
                        <i
                          class="bi"
                          :class="
                            lotForm.imageName === 'No image uploaded'
                              ? 'bi-image'
                              : 'bi-check-circle-fill'
                          "
                          aria-hidden="true"
                        ></i>
                        <span class="text-break">
                          Current file: {{ lotForm.imageName }}
                        </span>
                      </div>
                    </div>

                    <div class="inline-note note-warning mt-3">
                      <i
                        class="bi bi-exclamation-circle-fill"
                        aria-hidden="true"
                      ></i>
                      <span>
                        Heads up: Image uploads are currently turned off on the
                        server, so picking a file here will not save it yet.
                      </span>
                    </div>
                  </div>

                  <!-- Form Footer Actions -->
                  <div class="form-actions">
                    <div class="actions-flex">
                      <router-link
                        to="/admin/dashboard"
                        class="btn btn-cancel"
                      >
                        Cancel
                      </router-link>

                      <button
                        type="submit"
                        class="btn btn-primary btn-submit"
                        :disabled="isSubmitting"
                      >
                        <template v-if="isSubmitting">
                          <span
                            class="spinner-border spinner-border-sm me-2"
                            role="status"
                            aria-hidden="true"
                          ></span>
                          <span>Saving...</span>
                        </template>
                        <template v-else>
                          <i
                            class="bi me-2"
                            :class="
                              isEditMode ? 'bi-check2-circle' : 'bi-plus-lg'
                            "
                            aria-hidden="true"
                          ></i>
                          <span>
                            {{
                              isEditMode
                                ? 'Save Changes'
                                : 'Create Parking Lot'
                            }}
                          </span>
                        </template>
                      </button>
                    </div>
                  </div>
                </form>
              </div>
            </div>

            <!-- RIGHT: STICKY LIVE LISTING PREVIEW -->
            <aside class="col-lg-4">
              <div class="sidebar-sticky">
                <div class="preview-card mb-4">
                  <!-- Deep Navy Preview Banner -->
                  <div class="preview-banner">
                    <span class="preview-banner-pill">Listing Preview</span>

                    <div class="preview-badge" aria-hidden="true">P</div>

                    <div class="preview-banner-caption">
                      <h2 class="preview-lot-name mb-1">
                        {{ lotForm.lot_name || 'Parking lot name' }}
                      </h2>
                      <p class="preview-lot-address mb-0">
                        <i class="bi bi-geo-alt-fill" aria-hidden="true"></i>
                        <span>
                          {{
                            lotForm.address || 'Full address will show here'
                          }}
                        </span>
                      </p>
                    </div>

                    <span v-if="lotForm.pincode" class="preview-pincode">
                      {{ lotForm.pincode }}
                    </span>
                  </div>

                  <!-- Live Details Breakdown -->
                  <div class="preview-body">
                    <div class="preview-row">
                      <span class="preview-key">
                        <i class="bi bi-tag" aria-hidden="true"></i>
                        Hourly rate
                      </span>
                      <span
                        class="preview-val"
                        :class="{
                          'is-placeholder':
                            lotForm.price_per_hour === null ||
                            lotForm.price_per_hour === ''
                        }"
                      >
                        {{
                          lotForm.price_per_hour !== null &&
                          lotForm.price_per_hour !== ''
                            ? `₹${lotForm.price_per_hour}/hr`
                            : 'Not set'
                        }}
                      </span>
                    </div>

                    <div class="preview-row">
                      <span class="preview-key">
                        <i class="bi bi-car-front-fill" aria-hidden="true"></i>
                        Total spots
                      </span>
                      <span
                        class="preview-val"
                        :class="{
                          'is-placeholder':
                            lotForm.total_spots === null ||
                            lotForm.total_spots === ''
                        }"
                      >
                        {{
                          lotForm.total_spots !== null &&
                          lotForm.total_spots !== ''
                            ? lotForm.total_spots === 1
                              ? '1 spot'
                              : `${lotForm.total_spots} spots`
                            : 'Not set'
                        }}
                      </span>
                    </div>

                    <div class="preview-row border-0 pb-0">
                      <span class="preview-key">
                        <i class="bi bi-pin-map" aria-hidden="true"></i>
                        Pin code
                      </span>
                      <span
                        class="preview-val"
                        :class="{ 'is-placeholder': !lotForm.pincode }"
                      >
                        {{ lotForm.pincode || 'Not set' }}
                      </span>
                    </div>
                  </div>
                </div>

                <!-- Quiet Tips Card -->
                <div class="info-card">
                  <div class="d-flex align-items-center gap-2 mb-3">
                    <div class="info-icon-badge" aria-hidden="true">
                      <i class="bi bi-lightbulb"></i>
                    </div>
                    <h3 class="info-card-title mb-0">Good to know</h3>
                  </div>

                  <ul class="info-list list-unstyled mb-0">
                    <li>
                      <i class="bi bi-check-circle-fill" aria-hidden="true"></i>
                      <span>
                        Drivers see the lot name, full address, and hourly rate
                        in search results.
                      </span>
                    </li>
                    <li>
                      <i class="bi bi-check-circle-fill" aria-hidden="true"></i>
                      <span>
                        Double-check the pin code so nearby searches show the
                        right lot.
                      </span>
                    </li>
                    <li>
                      <i class="bi bi-check-circle-fill" aria-hidden="true"></i>
                      <span>
                        {{
                          isEditMode
                            ? 'Any updates go live as soon as you save.'
                            : 'Your new lot will appear on the admin dashboard right after saving.'
                        }}
                      </span>
                    </li>
                  </ul>
                </div>
              </div>
            </aside>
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
        imageFile: null,
        imageName: '',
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
    handleImageUpload(event) {
      const file = event.target.files[0];
      if (file) {
        this.lotForm.imageFile = file;
        this.lotForm.imageName = file.name;
        alert("Note: Image upload is currently disabled because the backend expects JSON. The selected file will not be saved.");
      }
    },
    async fetchLotData(lotId) {
      this.isLoading = true;
      this.errorMessage = '';
      try {
        const response = await axios.get(`${API_BASE_URL}/parking_lots/${lotId}`, {
          headers: this.getAuthHeaders()
        });
        const lotData = response.data;
        this.lotForm.id = lotData.id;
        this.lotForm.lot_name = lotData.lot_name;
        this.lotForm.address = lotData.address;
        this.lotForm.pincode = lotData.pincode;
        this.lotForm.price_per_hour = lotData.price_per_hour;
        this.lotForm.total_spots = lotData.total_spots;
        this.lotForm.imageName = lotData.image_name || 'No image uploaded';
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
      };
      

      try {
        if (this.isEditMode) {
          await axios.put(`${API_BASE_URL}/admin/update_lots/${this.lotForm.id}`, payload, {
            headers: this.getAuthHeaders()
          });
          alert(`Parking lot "${this.lotForm.lot_name}" has been updated!`);
        } else {
          await axios.post(`${API_BASE_URL}/admin/create_lots`, payload, {
            headers: this.getAuthHeaders()
          });
          alert(`New parking lot "${this.lotForm.lot_name}" has been created!`);
        }
        this.$router.push('/admin/dashboard');
      } catch (error) {
        console.error("Form submission failed:", error);
        this.errorMessage = (error.response?.data?.msg) || "An error occurred. Please check the details and try again.";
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
/* Shell & Design Tokens */
.manage-lot-page-wrapper {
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
  --warning: #b45309;
  --warning-soft: #fffbeb;
  --warning-border: #fde68a;
  --danger: #dc2626;
  --danger-soft: #fef2f2;
  --danger-border: #fecaca;
  --radius-card: 16px;
  --radius-input: 10px;
  --radius-btn: 10px;
  --shadow-sm: 0 1px 2px rgba(15, 23, 42, 0.04), 0 4px 14px rgba(15, 23, 42, 0.04);

  min-height: 100vh;
  display: flex;
  flex-direction: column;
  background-color: var(--bg-page);
  overflow-x: clip;
}

.manage-lot-page {
  flex: 1;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto,
    'Helvetica Neue', Arial, sans-serif;
  color: var(--text-primary);
  background-color: var(--bg-page);
}

/* Header Band */
.page-header {
  background-color: var(--bg-card);
  border-bottom: 1px solid var(--border-subtle);
  padding: 1.65rem 0 2.1rem;
}

.back-link {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.86rem;
  font-weight: 600;
  color: var(--brand-blue);
  text-decoration: none;
  padding: 0.3rem 0.65rem;
  margin-left: -0.65rem;
  border-radius: 8px;
  transition: background-color 0.15s ease, color 0.15s ease;
}

.back-link:hover {
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue-hover);
}

.header-flex {
  display: flex;
  align-items: flex-end;
  justify-content: space-between;
  gap: 1.25rem;
  flex-wrap: wrap;
}

.eyebrow-badge {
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
  line-height: 1.22;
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

.mode-chip {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.84rem;
  font-weight: 600;
  padding: 0.46rem 0.9rem;
  border-radius: 999px;
  white-space: nowrap;
  border: 1px solid var(--border-subtle);
}

.chip-new {
  background-color: #f8fafc;
  color: var(--brand-navy);
}

.chip-new i {
  color: var(--brand-blue);
}

.chip-edit {
  background-color: var(--warning-soft);
  border-color: var(--warning-border);
  color: var(--warning);
}

/* Main Content */
.page-content {
  padding: 2rem 0 4rem;
}

/* Form Card */
.form-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.form-section {
  padding: 1.65rem 1.85rem;
  border-bottom: 1px solid var(--border-subtle);
}

.section-heading-row {
  display: flex;
  align-items: flex-start;
  gap: 0.85rem;
  margin-bottom: 1.25rem;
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

.icon-slate {
  background-color: #f1f5f9;
  color: var(--brand-navy);
}

.section-title {
  font-size: 1.04rem;
  font-weight: 700;
  color: var(--brand-navy);
  margin-bottom: 0.16rem;
}

.section-desc {
  font-size: 0.87rem;
  line-height: 1.45;
  color: var(--text-secondary);
}

/* Inputs */
.field-label {
  font-size: 0.86rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 0.42rem;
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
  padding: 0.55rem 0.88rem;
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

.num-input {
  font-variant-numeric: tabular-nums;
}

.field-textarea {
  min-height: 92px;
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
  padding: 0.5rem 0.85rem;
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
  font-size: 0.79rem;
  line-height: 1.4;
  color: var(--text-secondary);
}

/* Upload Box */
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

.upload-box-header {
  display: flex;
  align-items: center;
  gap: 0.85rem;
}

.upload-icon {
  flex-shrink: 0;
  width: 40px;
  height: 40px;
  border-radius: 10px;
  background-color: #ffffff;
  border: 1px solid var(--border-subtle);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.18rem;
}

.upload-label {
  display: block;
  font-size: 0.9rem;
  font-weight: 600;
  color: var(--brand-navy);
  cursor: pointer;
}

.upload-subtext {
  font-size: 0.8rem;
  color: var(--text-secondary);
}

.file-input {
  font-size: 0.88rem;
  color: var(--text-primary);
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: 9px;
  padding: 0.45rem 0.7rem;
}

.file-input:focus {
  border-color: var(--brand-blue);
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.14);
}

.file-status-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.82rem;
  font-weight: 600;
  padding: 0.34rem 0.75rem;
  border-radius: 8px;
  border: 1px solid transparent;
  max-width: 100%;
}

.status-selected {
  background-color: var(--success-soft);
  border-color: var(--success-border);
  color: #15803d;
}

.status-muted {
  background-color: #ffffff;
  border-color: var(--border-subtle);
  color: var(--text-secondary);
  font-weight: 500;
}

/* Inline Callouts */
.inline-note {
  display: flex;
  align-items: flex-start;
  gap: 0.6rem;
  padding: 0.78rem 0.95rem;
  border-radius: 10px;
  font-size: 0.84rem;
  line-height: 1.5;
  border: 1px solid transparent;
}

.inline-note i {
  font-size: 0.95rem;
  margin-top: 0.14rem;
  flex-shrink: 0;
}

.note-info {
  background-color: var(--brand-blue-soft);
  border-color: #bfdbfe;
  color: #1e3a8a;
}

.note-info i {
  color: var(--brand-blue);
}

.note-warning {
  background-color: var(--warning-soft);
  border-color: var(--warning-border);
  color: #92400e;
}

.note-warning i {
  color: var(--warning);
}

/* Form Footer Actions */
.form-actions {
  padding: 1.35rem 1.85rem;
  background-color: #f8fafc;
  border-top: 1px solid var(--border-subtle);
}

.actions-flex {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 0.75rem;
}

.btn-cancel {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 46px;
  padding: 0.6rem 1.3rem;
  font-size: 0.93rem;
  font-weight: 600;
  color: #334155;
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: var(--radius-btn);
  text-decoration: none;
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.btn-cancel:hover {
  background-color: #f1f5f9;
  border-color: #94a3b8;
  color: var(--brand-navy);
}

.btn-submit {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 46px;
  padding: 0.6rem 1.6rem;
  font-size: 0.94rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
  transition: background-color 0.15s ease, border-color 0.15s ease,
    box-shadow 0.15s ease;
}

.btn-submit:hover:not(:disabled) {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 10px rgba(37, 99, 235, 0.28);
}

.btn-submit:focus-visible {
  outline: none;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.28);
}

.btn-submit:disabled {
  background-color: #93c5fd;
  border-color: #93c5fd;
  color: #ffffff;
  cursor: not-allowed;
  box-shadow: none;
  opacity: 1;
}

/* Sticky Right Preview Sidebar */
.sidebar-sticky {
  position: sticky;
  top: 1.5rem;
}

.preview-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.preview-banner {
  position: relative;
  min-height: 195px;
  padding: 1rem 1.25rem 1.15rem;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  background:
    radial-gradient(circle at 88% 16%, rgba(37, 99, 235, 0.48), transparent 58%),
    linear-gradient(135deg, #172554 0%, #1e3a8a 100%);
}

.preview-banner-pill {
  align-self: flex-start;
  font-size: 0.7rem;
  font-weight: 700;
  letter-spacing: 0.05em;
  text-transform: uppercase;
  color: #172554;
  background-color: rgba(255, 255, 255, 0.94);
  padding: 0.24rem 0.62rem;
  border-radius: 999px;
}

.preview-pincode {
  position: absolute;
  top: 0.95rem;
  right: 1rem;
  font-size: 0.72rem;
  font-weight: 600;
  letter-spacing: 0.03em;
  color: #ffffff;
  background-color: rgba(15, 23, 42, 0.48);
  border: 1px solid rgba(255, 255, 255, 0.22);
  padding: 0.2rem 0.56rem;
  border-radius: 7px;
  font-variant-numeric: tabular-nums;
}

.preview-badge {
  align-self: center;
  width: 44px;
  height: 44px;
  margin: 0.65rem 0;
  border-radius: 12px;
  background-color: rgba(255, 255, 255, 0.14);
  border: 1.5px solid rgba(255, 255, 255, 0.28);
  color: #ffffff;
  font-size: 1.35rem;
  font-weight: 800;
  display: flex;
  align-items: center;
  justify-content: center;
}

.preview-lot-name {
  font-size: 1.08rem;
  font-weight: 700;
  line-height: 1.28;
  color: #ffffff;
  word-break: break-word;
}

.preview-lot-address {
  display: flex;
  align-items: flex-start;
  gap: 0.38rem;
  font-size: 0.81rem;
  line-height: 1.4;
  color: #dbeafe;
  word-break: break-word;
}

.preview-lot-address i {
  margin-top: 0.14rem;
  flex-shrink: 0;
}

.preview-body {
  padding: 1.1rem 1.3rem 1.25rem;
}

.preview-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.75rem;
  padding: 0.62rem 0;
  border-bottom: 1px solid #f1f5f9;
}

.preview-key {
  display: inline-flex;
  align-items: center;
  gap: 0.45rem;
  font-size: 0.85rem;
  color: var(--text-secondary);
}

.preview-key i {
  color: var(--brand-blue);
  font-size: 0.88rem;
}

.preview-val {
  font-size: 0.9rem;
  font-weight: 700;
  color: var(--brand-navy);
  font-variant-numeric: tabular-nums;
  text-align: right;
}

.preview-val.is-placeholder {
  font-weight: 500;
  color: #94a3b8;
}

/* Info Card */
.info-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 1.3rem 1.35rem;
  box-shadow: var(--shadow-sm);
}

.info-icon-badge {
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

.info-card-title {
  font-size: 0.94rem;
  font-weight: 600;
  color: var(--brand-navy);
}

.info-list {
  display: flex;
  flex-direction: column;
  gap: 0.7rem;
}

.info-list li {
  display: flex;
  align-items: flex-start;
  gap: 0.6rem;
  font-size: 0.84rem;
  line-height: 1.5;
  color: #475569;
}

.info-list i {
  color: var(--success);
  font-size: 0.85rem;
  margin-top: 0.2rem;
  flex-shrink: 0;
}

/* States & Error Banner */
.state-card {
  padding: 4.5rem 1.5rem;
}

.state-spinner {
  width: 2.25rem;
  height: 2.25rem;
  color: var(--brand-blue);
}

.state-title {
  font-size: 1.12rem;
  font-weight: 600;
  color: var(--brand-navy);
  margin-bottom: 0.35rem;
}

.state-text {
  font-size: 0.92rem;
  line-height: 1.55;
  color: var(--text-secondary);
  max-width: 390px;
}

.alert-banner {
  display: flex;
  align-items: flex-start;
  gap: 0.75rem;
  padding: 1rem 1.2rem;
  border-radius: 12px;
  font-size: 0.91rem;
  line-height: 1.5;
  border: 1px solid transparent;
}

.alert-banner-danger {
  background-color: var(--danger-soft);
  border-color: var(--danger-border);
  color: #991b1b;
}

.alert-banner-danger i {
  color: var(--danger);
  font-size: 1.12rem;
  margin-top: 0.12rem;
  flex-shrink: 0;
}

/* Responsive Adjustments */
@media (max-width: 991.98px) {
  .sidebar-sticky {
    position: static;
  }

  .page-content {
    padding: 1.6rem 0 3rem;
  }
}

@media (max-width: 575.98px) {
  .page-header {
    padding: 1.35rem 0 1.6rem;
  }

  .form-section,
  .form-actions {
    padding-left: 1.25rem;
    padding-right: 1.25rem;
  }

  .upload-box {
    padding: 1rem;
  }

  .actions-flex {
    flex-direction: column-reverse;
    align-items: stretch;
  }

  .btn-submit,
  .btn-cancel {
    width: 100%;
  }
}
</style>