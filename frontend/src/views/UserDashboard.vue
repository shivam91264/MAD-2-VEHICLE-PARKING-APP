<template>
  <div class="dashboard-page-wrapper">
    <Navbar />

    <main class="dashboard-page">
      <!-- PAGE HEADER -->
      <header class="page-header">
        <div class="container">
          <div class="header-flex">
            <div>
              <span class="eyebrow-badge mb-2">
                <i class="bi bi-grid-1x2" aria-hidden="true"></i>
                Dashboard
              </span>
              <h1 class="page-title">My Dashboard</h1>
              <p class="page-subtitle mb-0">
                Update your contact details, check active bookings, and look
                back at past parking visits.
              </p>
            </div>

            <router-link
              to="/user/parking"
              class="btn btn-primary btn-header-cta"
            >
              <i class="bi bi-search me-2" aria-hidden="true"></i>
              <span>Find Parking</span>
            </router-link>
          </div>
        </div>
      </header>

      <!-- MAIN CONTENT -->
      <section class="page-content">
        <div class="container">
          <!-- LOADING STATE -->
          <div v-if="isLoading" class="state-card text-center">
            <div class="spinner-border state-spinner mb-3" role="status">
              <span class="visually-hidden">Loading...</span>
            </div>
            <h2 class="state-title">Loading your dashboard...</h2>
            <p class="state-text mx-auto mb-0">
              Please wait while we fetch your profile and bookings.
            </p>
          </div>

          <!-- ERROR STATE -->
          <div
            v-else-if="errorMessage"
            class="alert-banner alert-banner-danger"
            role="alert"
          >
            <i class="bi bi-exclamation-triangle-fill" aria-hidden="true"></i>
            <div>
              <strong class="d-block mb-1">Couldn't load your dashboard</strong>
              <span>{{ errorMessage }}</span>
            </div>
          </div>

          <!-- DASHBOARD BODY -->
          <div v-else>
            <!-- QUICK SUMMARY STATS (from existing booking arrays) -->
            <div class="row g-3 mb-4">
              <div class="col-6 col-md-4">
                <div class="stat-card">
                  <div class="stat-icon icon-blue" aria-hidden="true">
                    <i class="bi bi-car-front-fill"></i>
                  </div>
                  <div class="min-w-0">
                    <span class="stat-label">Active bookings</span>
                    <span class="stat-value">{{ currentBookings.length }}</span>
                  </div>
                </div>
              </div>

              <div class="col-6 col-md-4">
                <div class="stat-card">
                  <div class="stat-icon icon-green" aria-hidden="true">
                    <i class="bi bi-clock-history"></i>
                  </div>
                  <div class="min-w-0">
                    <span class="stat-label">Past bookings</span>
                    <span class="stat-value">{{ bookingHistory.length }}</span>
                  </div>
                </div>
              </div>

              <div class="col-12 col-md-4">
                <div class="stat-card">
                  <div class="stat-icon icon-navy" aria-hidden="true">
                    <i class="bi bi-journal-text"></i>
                  </div>
                  <div class="min-w-0">
                    <span class="stat-label">Total bookings</span>
                    <span class="stat-value">
                      {{ currentBookings.length + bookingHistory.length }}
                    </span>
                  </div>
                </div>
              </div>
            </div>

            <!-- TWO-COLUMN LAYOUT -->
            <div class="row g-4 align-items-start">
              <!-- LEFT: MY PROFILE CARD -->
              <aside class="col-lg-5 col-xl-4">
                <div class="profile-card">
                  <!-- Card Cover & Avatar -->
                  <div class="profile-cover">
                    <div class="profile-cover-top">
                      <span class="profile-cover-label">My Profile</span>
                      <span v-if="editing" class="editing-pill">Editing</span>
                    </div>
                  </div>

                  <div class="profile-header-body text-center">
                    <div class="avatar-wrap mx-auto">
                      <div
                        class="profile-avatar-placeholder"
                        aria-hidden="true"
                      >
                        <span class="avatar-text">
                          {{
                            user.full_name
                              ? user.full_name.charAt(0).toUpperCase()
                              : 'U'
                          }}
                        </span>
                      </div>
                      <img
                        v-if="user.image"
                        :src="user.image"
                        alt="Profile Image"
                        class="profile-image"
                        @error="$event.target.style.display = 'none'"
                      />
                    </div>

                    <h2 class="profile-name mb-1">
                      {{ user.full_name || 'Driver Account' }}
                    </h2>
                    <p class="profile-email mb-0">
                      {{ user.email || 'N/A' }}
                    </p>
                  </div>

                  <!-- Card Details / Edit Form -->
                  <div class="profile-card-body">
                    <!-- EDIT MODE -->
                    <div v-if="editing" class="edit-form">
                      <div class="mb-3">
                        <label
                          for="editFullName"
                          class="form-label field-label"
                        >
                          Full Name
                        </label>
                        <div class="input-group custom-input-group">
                          <span class="input-group-text" aria-hidden="true">
                            <i class="bi bi-person"></i>
                          </span>
                          <input
                            id="editFullName"
                            type="text"
                            class="form-control field-input"
                            v-model="editForm.full_name"
                            placeholder="Enter full name"
                          />
                        </div>
                      </div>

                      <div class="mb-3">
                        <label for="editEmail" class="form-label field-label">
                          Email
                        </label>
                        <div class="input-group custom-input-group">
                          <span class="input-group-text" aria-hidden="true">
                            <i class="bi bi-envelope"></i>
                          </span>
                          <input
                            id="editEmail"
                            type="email"
                            class="form-control field-input field-disabled"
                            v-model="editForm.email"
                            disabled
                          />
                        </div>
                        <span class="field-hint d-block mt-1">
                          Your email address can't be changed here.
                        </span>
                      </div>

                      <div class="mb-3">
                        <label for="editPhone" class="form-label field-label">
                          Phone
                        </label>
                        <div class="input-group custom-input-group">
                          <span class="input-group-text" aria-hidden="true">
                            <i class="bi bi-telephone"></i>
                          </span>
                          <input
                            id="editPhone"
                            type="tel"
                            class="form-control field-input"
                            v-model="editForm.phone"
                            placeholder="e.g., +91 1234567890"
                          />
                        </div>
                      </div>

                      <div class="mb-3">
                        <label for="editAddress" class="form-label field-label">
                          Address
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
                            id="editAddress"
                            class="form-control field-input field-textarea"
                            v-model="editForm.address"
                            rows="2"
                            placeholder="Enter your address"
                          ></textarea>
                        </div>
                      </div>

                      <div class="mb-4">
                        <label for="editPincode" class="form-label field-label">
                          Pin Code
                        </label>
                        <div class="input-group custom-input-group">
                          <span class="input-group-text" aria-hidden="true">
                            <i class="bi bi-pin-map"></i>
                          </span>
                          <input
                            id="editPincode"
                            type="text"
                            class="form-control field-input"
                            v-model="editForm.pincode"
                            placeholder="Enter pincode"
                          />
                        </div>
                      </div>

                      <div class="edit-actions">
                        <button
                          type="button"
                          class="btn btn-cancel flex-fill"
                          @click="toggleEdit"
                        >
                          Cancel
                        </button>
                        <button
                          type="button"
                          class="btn btn-primary btn-save flex-fill"
                          @click="saveProfile"
                        >
                          Save Changes
                        </button>
                      </div>
                    </div>

                    <!-- VIEW MODE -->
                    <div v-else>
                      <ul class="profile-info-list list-unstyled mb-0">
                        <li class="profile-info-row">
                          <span class="info-key">
                            <i class="bi bi-person" aria-hidden="true"></i>
                            Name
                          </span>
                          <span
                            class="info-val"
                            :class="{ 'is-empty': !user.full_name }"
                          >
                            {{ user.full_name || 'N/A' }}
                          </span>
                        </li>

                        <li class="profile-info-row">
                          <span class="info-key">
                            <i class="bi bi-envelope" aria-hidden="true"></i>
                            Email
                          </span>
                          <span
                            class="info-val"
                            :class="{ 'is-empty': !user.email }"
                          >
                            {{ user.email || 'N/A' }}
                          </span>
                        </li>

                        <li class="profile-info-row">
                          <span class="info-key">
                            <i class="bi bi-telephone" aria-hidden="true"></i>
                            Phone
                          </span>
                          <span
                            class="info-val"
                            :class="{ 'is-empty': !user.phone }"
                          >
                            {{ user.phone || 'Not provided' }}
                          </span>
                        </li>

                        <li class="profile-info-row info-row-address">
                          <span class="info-key">
                            <i class="bi bi-building" aria-hidden="true"></i>
                            Address
                          </span>
                          <span
                            class="info-val"
                            :class="{ 'is-empty': !user.address }"
                          >
                            {{ user.address || 'Not provided' }}
                          </span>
                        </li>

                        <li class="profile-info-row border-0 pb-0">
                          <span class="info-key">
                            <i class="bi bi-pin-map" aria-hidden="true"></i>
                            Pin Code
                          </span>
                          <span
                            class="info-val"
                            :class="{ 'is-empty': !user.pincode }"
                          >
                            {{ user.pincode || 'Not provided' }}
                          </span>
                        </li>
                      </ul>

                      <button
                        type="button"
                        class="btn btn-primary btn-edit-profile w-100 mt-4"
                        @click="toggleEdit"
                      >
                        <i class="bi bi-pencil-square me-2" aria-hidden="true"></i>
                        <span>Edit Profile</span>
                      </button>
                    </div>
                  </div>
                </div>
              </aside>

              <!-- RIGHT: CURRENT BOOKINGS & BOOKING HISTORY -->
              <div class="col-lg-7 col-xl-8">
                <!-- CURRENT BOOKINGS CARD -->
                <section class="panel-card mb-4">
                  <div class="panel-header">
                    <div class="d-flex align-items-start gap-3">
                      <div class="section-icon" aria-hidden="true">
                        <i class="bi bi-pin-map-fill"></i>
                      </div>
                      <div>
                        <div class="d-flex align-items-center gap-2 flex-wrap">
                          <h2 class="panel-title mb-0">Current Bookings</h2>
                          <span
                            v-if="currentBookings.length > 0"
                            class="count-pill"
                          >
                            {{ currentBookings.length }}
                          </span>
                        </div>
                        <p class="panel-subtitle mb-0">
                          Your ongoing and active parking reservations.
                        </p>
                      </div>
                    </div>
                  </div>

                  <div class="panel-body">
                    <ul
                      v-if="currentBookings.length > 0"
                      class="booking-list list-unstyled mb-0"
                    >
                      <li
                        v-for="booking in currentBookings"
                        :key="booking.id"
                        class="booking-item"
                      >
                        <div class="booking-item-main">
                          <div class="booking-badge-icon active-icon" aria-hidden="true">
                            <i class="bi bi-p-square-fill"></i>
                          </div>

                          <div class="min-w-0 flex-grow-1">
                            <div class="booking-title-row">
                              <h3 class="booking-lot-name mb-0">
                                {{
                                  booking.lot_info
                                    ? booking.lot_info.lot_name
                                    : 'N/A'
                                }}
                              </h3>
                              <span
                                v-if="booking.status"
                                class="status-pill pill-active text-capitalize"
                              >
                                <span class="status-dot" aria-hidden="true"></span>
                                {{ booking.status }}
                              </span>
                            </div>

                            <p class="booking-meta mb-0">
                              <i class="bi bi-calendar3" aria-hidden="true"></i>
                              <span>
                                {{ formatBookingDateTime(booking.start_time) }}
                              </span>
                            </p>
                          </div>
                        </div>

                        <div class="booking-item-action">
                          <router-link
                            :to="`/user/booking-details/${booking.id}`"
                            class="btn btn-primary btn-details"
                          >
                            <span>View Details</span>
                            <i
                              class="bi bi-arrow-right ms-2"
                              aria-hidden="true"
                            ></i>
                          </router-link>
                        </div>
                      </li>
                    </ul>

                    <div v-else class="empty-block text-center">
                      <div class="empty-icon mx-auto mb-3" aria-hidden="true">
                        <i class="bi bi-car-front"></i>
                      </div>
                      <h3 class="empty-title">No active bookings</h3>
                      <p class="empty-text mx-auto mb-4">
                        You have no active bookings right now. Reserve a spot
                        whenever you need to park.
                      </p>
                      <router-link
                        to="/user/parking"
                        class="btn btn-find-empty"
                      >
                        <i class="bi bi-search me-2" aria-hidden="true"></i>
                        <span>Find Parking</span>
                      </router-link>
                    </div>
                  </div>
                </section>

                <!-- BOOKING HISTORY CARD -->
                <section class="panel-card">
                  <div class="panel-header panel-header-wrap">
                    <div class="d-flex align-items-start gap-3">
                      <div class="section-icon icon-slate" aria-hidden="true">
                        <i class="bi bi-clock-history"></i>
                      </div>
                      <div>
                        <h2 class="panel-title mb-0">Booking History</h2>
                        <p class="panel-subtitle mb-0">
                          Completed and cancelled parking visits.
                        </p>
                      </div>
                    </div>

                    <button
                      type="button"
                      class="btn btn-download"
                      :disabled="bookingHistory.length === 0"
                    >
                      <i class="bi bi-download me-2" aria-hidden="true"></i>
                      <span>Download Full History</span>
                    </button>
                  </div>

                  <div class="panel-body">
                    <ul
                      v-if="bookingHistory.length > 0"
                      class="booking-list list-unstyled mb-0"
                    >
                      <li
                        v-for="booking in bookingHistory"
                        :key="booking.id"
                        class="booking-item history-item"
                      >
                        <div class="booking-item-main">
                          <div
                            class="booking-badge-icon"
                            :class="
                              booking.status === 'canceled'
                                ? 'cancelled-icon'
                                : booking.status === 'completed'
                                  ? 'completed-icon'
                                  : 'info-icon'
                            "
                            aria-hidden="true"
                          >
                            <i
                              class="bi"
                              :class="
                                booking.status === 'canceled'
                                  ? 'bi-x-circle'
                                  : booking.status === 'completed'
                                    ? 'bi-check-circle'
                                    : 'bi-clock'
                              "
                            ></i>
                          </div>

                          <div class="min-w-0 flex-grow-1">
                            <h3 class="booking-lot-name mb-1">
                              {{
                                booking.lot_info
                                  ? booking.lot_info.lot_name
                                  : 'N/A'
                              }}
                            </h3>
                            <p class="booking-meta mb-0">
                              <i class="bi bi-calendar3" aria-hidden="true"></i>
                              <span>
                                {{ formatBookingDateTime(booking.start_time) }}
                              </span>
                            </p>
                          </div>
                        </div>

                        <div class="history-status-wrap">
                          <span
                            v-if="booking.status === 'canceled'"
                            class="status-pill pill-danger"
                          >
                            Cancelled
                          </span>

                          <div
                            v-else-if="booking.status === 'completed'"
                            class="history-completed-group"
                          >
                            <span class="status-pill pill-success amount-pill">
                              ₹{{
                                booking.total_cost
                                  ? booking.total_cost.toFixed(2)
                                  : '0.00'
                              }}
                            </span>
                            <span class="status-sublabel">Completed</span>
                          </div>

                          <span
                            v-else
                            class="status-pill pill-info text-capitalize"
                          >
                            {{ booking.status }}
                          </span>
                        </div>
                      </li>
                    </ul>

                    <div v-else class="empty-block text-center">
                      <div
                        class="empty-icon empty-icon-muted mx-auto mb-3"
                        aria-hidden="true"
                      >
                        <i class="bi bi-journal-text"></i>
                      </div>
                      <h3 class="empty-title">Your booking history is empty</h3>
                      <p class="empty-text mx-auto mb-0">
                        Completed and cancelled parking visits will show up here
                        after you use a spot.
                      </p>
                    </div>
                  </div>
                </section>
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
import { API_BASE_URL } from '../api';

export default {
  name: 'UserDashboard',
  components: {
    Navbar,
    Footer
  },
  data() {
    return {
      editing: false,
      isLoading: false,
      errorMessage: '',
      user: {
        id: null,
        full_name: '',
        email: '',
        phone: '',
        address: '',
        pincode: '',
        image: ''
      },
      editForm: {
        full_name: '',
        email: '',
        phone: '',
        address: '',
        pincode: '',
        image: ''
      },
      currentBookings: [],
      bookingHistory: []
    };
  },
  async created() {
    await this.fetchDashboardData();
  },
  methods: {
    async fetchDashboardData() {
      this.isLoading = true;
      this.errorMessage = '';
      try {
        const token = localStorage.getItem('authToken');
        if (!token) {
          this.$router.push('/login');
          return;
        }

        const profileResponse = await axios.get(`${API_BASE_URL}/user_profile`, {
          headers: { 'Authorization': `Bearer ${token}` }
        });
        this.user = { ...profileResponse.data };
        if (this.user.pin_code && !this.user.pincode) {
          this.user.pincode = this.user.pin_code;
          delete this.user.pin_code;
        }
        if (!this.user.image) {
          this.user.image = '';
        }

        const bookingsResponse = await axios.get(`${API_BASE_URL}/user_bookings`, {
          headers: { 'Authorization': `Bearer ${token}` }
        });

        const allBookings = bookingsResponse.data;

        this.currentBookings = allBookings.filter(b => b.status === 'Active' || b.status === 'Parked' || b.status === 'occupied');
        this.bookingHistory = allBookings.filter(b => b.status !== 'Active' && b.status !== 'Parked' && b.status !== 'occupied');

      } catch (error) {
        console.error("Error fetching dashboard data:", error);
        this.errorMessage = "Failed to load dashboard data. Please check your internet connection or try again later.";
        if (error.response && error.response.status === 401) {
          this.$router.push('/login');
        }
      } finally {
        this.isLoading = false;
      }
    },
    toggleEdit() {
      this.editing = !this.editing;
      if (this.editing) {
        this.editForm = JSON.parse(JSON.stringify(this.user));
      }
    },
    async saveProfile() {
      this.isLoading = true;
      this.errorMessage = '';
      try {
        const token = localStorage.getItem('authToken');

        const dataToUpdate = {
          full_name: this.editForm.full_name,
          phone: this.editForm.phone,
          address: this.editForm.address,
          pincode: this.editForm.pincode 
        };


        await axios.patch(`${API_BASE_URL}/edit_user_profile`, dataToUpdate, {
          headers: { 'Authorization': `Bearer ${token}` }
        });

        await this.fetchDashboardData();
        this.editing = false; 
        alert("Profile updated successfully!");
      } catch (error) {
        console.error("Error saving profile:", error.response ? error.response.data : error.message);
        this.errorMessage = error.response && error.response.data && error.response.data.message
          ? error.response.data.message
          : "Failed to save profile changes. Please try again.";
      } finally {
        this.isLoading = false;
      }
    },
    handleImageUpload(event) {
      const file = event.target.files[0];
      if (file) {
        const reader = new FileReader();
        reader.onload = (e) => {
          this.editForm.image = e.target.result;

        };
        reader.readAsDataURL(file);
      }
    },

    viewBookingDetails(bookingId) {
      this.$router.push(`/user/booking-details/${bookingId}`);
    },
    formatBookingDateTime(isoString) {
      if (!isoString) return 'N/A';
      const date = new Date(isoString);
      if (isNaN(date.getTime())) {
        return 'Invalid Date';
      }
      return date.toLocaleDateString(undefined, { year: 'numeric', month: 'long', day: 'numeric' }) +
        ' at ' +
        date.toLocaleTimeString(undefined, { hour: '2-digit', minute: '2-digit', hour12: true });
    }
  }
};
</script>

<style scoped>
/* Shell & Design Tokens */
.dashboard-page-wrapper {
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
  --info: #0369a1;
  --info-soft: #f0f9ff;
  --info-border: #bae6fd;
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

.dashboard-page {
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
  padding: 2rem 0 2.15rem;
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

.btn-header-cta {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  padding: 0.6rem 1.35rem;
  font-size: 0.92rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.22);
  white-space: nowrap;
  transition: background-color 0.15s ease, border-color 0.15s ease,
    box-shadow 0.15s ease;
}

.btn-header-cta:hover {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 10px rgba(37, 99, 235, 0.28);
}

/* Main Content */
.page-content {
  padding: 2rem 0 4rem;
}

/* Summary Stat Cards */
.stat-card {
  display: flex;
  align-items: center;
  gap: 0.95rem;
  height: 100%;
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: 14px;
  padding: 1.05rem 1.25rem;
  box-shadow: var(--shadow-sm);
}

.stat-icon {
  flex-shrink: 0;
  width: 44px;
  height: 44px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
}

.icon-blue {
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
}

.icon-green {
  background-color: var(--success-soft);
  color: var(--success);
}

.icon-navy {
  background-color: #f1f5f9;
  color: var(--brand-navy);
}

.stat-label {
  display: block;
  font-size: 0.8rem;
  font-weight: 500;
  color: var(--text-secondary);
  margin-bottom: 0.12rem;
}

.stat-value {
  display: block;
  font-size: 1.45rem;
  font-weight: 700;
  line-height: 1.15;
  color: var(--brand-navy);
  font-variant-numeric: tabular-nums;
}

/* Profile Card */
.profile-card {
  position: sticky;
  top: 1.5rem;
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.profile-cover {
  height: 92px;
  padding: 1rem 1.35rem 0;
  background:
    radial-gradient(circle at 88% 18%, rgba(37, 99, 235, 0.5), transparent 58%),
    linear-gradient(135deg, #172554 0%, #1e3a8a 100%);
}

.profile-cover-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 0.5rem;
}

.profile-cover-label {
  font-size: 0.76rem;
  font-weight: 600;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: #dbeafe;
}

.editing-pill {
  font-size: 0.72rem;
  font-weight: 600;
  color: #ffffff;
  background-color: rgba(255, 255, 255, 0.18);
  border: 1px solid rgba(255, 255, 255, 0.28);
  padding: 0.16rem 0.6rem;
  border-radius: 999px;
}

.profile-header-body {
  padding: 0 1.5rem 1.25rem;
  border-bottom: 1px solid #f1f5f9;
}

.avatar-wrap {
  position: relative;
  width: 96px;
  height: 96px;
  margin-top: -48px;
  margin-bottom: 0.85rem;
  border-radius: 50%;
  background-color: #ffffff;
  border: 4px solid #ffffff;
  box-shadow: 0 6px 18px rgba(15, 23, 42, 0.12);
  overflow: hidden;
}

.profile-avatar-placeholder {
  position: absolute;
  inset: 0;
  z-index: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
  color: #ffffff;
  font-size: 2.35rem;
  font-weight: 700;
  user-select: none;
}

.profile-image {
  position: absolute;
  inset: 0;
  z-index: 2;
  width: 100%;
  height: 100%;
  object-fit: cover;
  object-position: center;
  display: block;
}

.profile-name {
  font-size: 1.18rem;
  font-weight: 700;
  line-height: 1.3;
  color: var(--brand-navy);
  word-break: break-word;
}

.profile-email {
  font-size: 0.86rem;
  color: var(--text-secondary);
  word-break: break-all;
}

.profile-card-body {
  padding: 1.35rem 1.5rem 1.5rem;
}

/* Profile View List */
.profile-info-list {
  display: flex;
  flex-direction: column;
}

.profile-info-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 0.72rem 0;
  border-bottom: 1px solid #f1f5f9;
}

.info-row-address {
  align-items: flex-start;
}

.info-key {
  display: inline-flex;
  align-items: center;
  gap: 0.48rem;
  font-size: 0.84rem;
  font-weight: 500;
  color: var(--text-secondary);
  flex-shrink: 0;
}

.info-key i {
  color: var(--brand-blue);
  font-size: 0.9rem;
}

.info-val {
  font-size: 0.89rem;
  font-weight: 600;
  line-height: 1.45;
  color: var(--text-primary);
  text-align: right;
  word-break: break-word;
}

.info-val.is-empty {
  font-weight: 500;
  color: #94a3b8;
}

/* Profile Edit Form */
.field-label {
  font-size: 0.84rem;
  font-weight: 600;
  color: var(--text-primary);
  margin-bottom: 0.36rem;
}

.field-input {
  min-height: 44px;
  font-size: 0.91rem;
  color: var(--text-primary);
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  padding: 0.5rem 0.82rem;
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

.field-disabled {
  background-color: #f1f5f9;
  color: var(--text-secondary);
  cursor: not-allowed;
}

.field-textarea {
  min-height: 68px;
  resize: vertical;
  line-height: 1.48;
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
  padding: 0.45rem 0.78rem;
}

.textarea-input-group > .textarea-addon {
  align-items: flex-start;
  padding-top: 0.65rem;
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
  font-size: 0.76rem;
  color: var(--text-secondary);
}

.edit-actions {
  display: flex;
  gap: 0.65rem;
}

.btn-cancel {
  min-height: 44px;
  font-size: 0.9rem;
  font-weight: 600;
  color: #334155;
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: var(--radius-btn);
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.btn-cancel:hover {
  background-color: #f1f5f9;
  border-color: #94a3b8;
  color: var(--brand-navy);
}

.btn-save,
.btn-edit-profile {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 44px;
  font-size: 0.91rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: var(--radius-btn);
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.2);
  transition: background-color 0.15s ease, border-color 0.15s ease,
    box-shadow 0.15s ease;
}

.btn-save:hover,
.btn-edit-profile:hover {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
  box-shadow: 0 4px 10px rgba(37, 99, 235, 0.28);
}

/* Booking Panel Cards */
.panel-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  box-shadow: var(--shadow-sm);
  overflow: hidden;
}

.panel-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 1.35rem 1.6rem;
  border-bottom: 1px solid var(--border-subtle);
  background-color: #ffffff;
}

.panel-header-wrap {
  flex-wrap: wrap;
}

.section-icon {
  flex-shrink: 0;
  width: 40px;
  height: 40px;
  border-radius: 10px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.08rem;
}

.icon-slate {
  background-color: #f1f5f9;
  color: var(--brand-navy);
}

.panel-title {
  font-size: 1.08rem;
  font-weight: 700;
  color: var(--brand-navy);
}

.count-pill {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-width: 24px;
  height: 22px;
  padding: 0 0.5rem;
  font-size: 0.74rem;
  font-weight: 700;
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  border: 1px solid #bfdbfe;
  border-radius: 999px;
  font-variant-numeric: tabular-nums;
}

.panel-subtitle {
  font-size: 0.85rem;
  color: var(--text-secondary);
  margin-top: 0.14rem;
}

.btn-download {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 38px;
  padding: 0.45rem 0.95rem;
  font-size: 0.83rem;
  font-weight: 600;
  color: var(--brand-navy);
  background-color: #ffffff;
  border: 1px solid #cbd5e1;
  border-radius: 9px;
  white-space: nowrap;
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.btn-download:hover:not(:disabled) {
  background-color: #f1f5f9;
  border-color: #94a3b8;
  color: var(--brand-navy);
}

.btn-download:disabled {
  background-color: #f8fafc;
  border-color: #e2e8f0;
  color: #94a3b8;
  cursor: not-allowed;
  opacity: 1;
}

.panel-body {
  padding: 0.35rem 1.6rem;
}

/* Booking Lists */
.booking-list {
  display: flex;
  flex-direction: column;
}

.booking-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 1rem;
  padding: 1.1rem 0;
  border-bottom: 1px solid #f1f5f9;
}

.booking-item:last-child {
  border-bottom: 0;
}

.booking-item-main {
  display: flex;
  align-items: flex-start;
  gap: 0.9rem;
  min-width: 0;
  flex: 1;
}

.booking-badge-icon {
  flex-shrink: 0;
  width: 40px;
  height: 40px;
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.08rem;
}

.active-icon {
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
}

.completed-icon {
  background-color: var(--success-soft);
  color: var(--success);
}

.cancelled-icon {
  background-color: var(--danger-soft);
  color: var(--danger);
}

.info-icon {
  background-color: var(--info-soft);
  color: var(--info);
}

.booking-title-row {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.5rem;
  margin-bottom: 0.25rem;
}

.booking-lot-name {
  font-size: 0.97rem;
  font-weight: 700;
  line-height: 1.35;
  color: var(--brand-navy);
  word-break: break-word;
}

.booking-meta {
  display: flex;
  align-items: center;
  gap: 0.4rem;
  font-size: 0.84rem;
  color: var(--text-secondary);
}

.booking-meta i {
  font-size: 0.8rem;
  flex-shrink: 0;
}

.booking-item-action {
  flex-shrink: 0;
}

.btn-details {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 38px;
  padding: 0.45rem 1rem;
  font-size: 0.85rem;
  font-weight: 600;
  color: #ffffff;
  background-color: var(--brand-blue);
  border: 1px solid var(--brand-blue);
  border-radius: 9px;
  white-space: nowrap;
  box-shadow: 0 2px 5px rgba(37, 99, 235, 0.18);
  transition: background-color 0.15s ease, border-color 0.15s ease;
}

.btn-details:hover {
  background-color: var(--brand-blue-hover);
  border-color: var(--brand-blue-hover);
  color: #ffffff;
}

/* Status Pills */
.status-pill {
  display: inline-flex;
  align-items: center;
  gap: 0.36rem;
  font-size: 0.76rem;
  font-weight: 600;
  padding: 0.26rem 0.7rem;
  border-radius: 999px;
  border: 1px solid transparent;
  white-space: nowrap;
}

.status-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background-color: currentColor;
  flex-shrink: 0;
}

.pill-active {
  background-color: var(--brand-blue-soft);
  border-color: #bfdbfe;
  color: var(--brand-blue);
}

.pill-success {
  background-color: var(--success-soft);
  border-color: var(--success-border);
  color: #15803d;
}

.pill-danger {
  background-color: var(--danger-soft);
  border-color: var(--danger-border);
  color: #b91c1c;
}

.pill-info {
  background-color: var(--info-soft);
  border-color: var(--info-border);
  color: var(--info);
}

.history-status-wrap {
  flex-shrink: 0;
  text-align: right;
}

.history-completed-group {
  display: flex;
  flex-direction: column;
  align-items: flex-end;
  gap: 0.18rem;
}

.amount-pill {
  font-size: 0.84rem;
  font-weight: 700;
  font-variant-numeric: tabular-nums;
}

.status-sublabel {
  font-size: 0.72rem;
  font-weight: 500;
  color: var(--text-secondary);
}

/* Empty & Loading States */
.empty-block {
  padding: 2.35rem 1rem 2.5rem;
}

.empty-icon {
  width: 52px;
  height: 52px;
  border-radius: 13px;
  background-color: var(--brand-blue-soft);
  color: var(--brand-blue);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.35rem;
}

.empty-icon-muted {
  background-color: #f1f5f9;
  color: var(--text-secondary);
}

.empty-title {
  font-size: 1.02rem;
  font-weight: 600;
  color: var(--brand-navy);
  margin-bottom: 0.3rem;
}

.empty-text {
  font-size: 0.89rem;
  line-height: 1.55;
  color: var(--text-secondary);
  max-width: 380px;
}

.btn-find-empty {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  min-height: 40px;
  padding: 0.5rem 1.15rem;
  font-size: 0.88rem;
  font-weight: 600;
  color: var(--brand-blue);
  background-color: var(--brand-blue-soft);
  border: 1px solid #bfdbfe;
  border-radius: 9px;
  transition: background-color 0.15s ease, color 0.15s ease,
    border-color 0.15s ease;
}

.btn-find-empty:hover {
  background-color: var(--brand-blue);
  border-color: var(--brand-blue);
  color: #ffffff;
}

.state-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border-subtle);
  border-radius: var(--radius-card);
  padding: 4.5rem 1.5rem;
  box-shadow: var(--shadow-sm);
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
  max-width: 400px;
}

/* Error Banner */
.alert-banner {
  display: flex;
  align-items: flex-start;
  gap: 0.75rem;
  padding: 1rem 1.2rem;
  border-radius: 12px;
  font-size: 0.92rem;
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
  font-size: 1.15rem;
  margin-top: 0.12rem;
  flex-shrink: 0;
}

/* Responsive Adjustments */
@media (max-width: 991.98px) {
  .profile-card {
    position: static;
  }

  .page-content {
    padding: 1.6rem 0 3rem;
  }
}

@media (max-width: 575.98px) {
  .page-header {
    padding: 1.5rem 0 1.65rem;
  }

  .btn-header-cta {
    width: 100%;
  }

  .stat-card {
    padding: 0.9rem 1rem;
    gap: 0.75rem;
  }

  .stat-icon {
    width: 38px;
    height: 38px;
    font-size: 1.05rem;
  }

  .stat-value {
    font-size: 1.25rem;
  }

  .profile-header-body,
  .profile-card-body {
    padding-left: 1.25rem;
    padding-right: 1.25rem;
  }

  .panel-header {
    padding: 1.15rem 1.25rem;
  }

  .panel-body {
    padding: 0.25rem 1.25rem;
  }

  .btn-download {
    width: 100%;
  }

  .booking-item:not(.history-item) {
    flex-direction: column;
    align-items: stretch;
  }

  .booking-item:not(.history-item) .booking-item-action .btn-details {
    width: 100%;
  }

  .history-item {
    align-items: flex-start;
  }
}
</style>